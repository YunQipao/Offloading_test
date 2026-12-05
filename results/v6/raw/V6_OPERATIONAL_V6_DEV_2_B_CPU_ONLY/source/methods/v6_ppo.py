"""CPU masked autoregressive PPO baseline; source-only until external V6 gates.

The policy receives only a public DecisionView. No simulator/kernel import is
permitted here. The runner owns physical reward construction, resource limits,
durable accounting, seed allocation, and source/config/learned-data approval.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import math
import os
from pathlib import Path
from typing import Any, Callable, Mapping, Protocol, Sequence

import torch
from torch import Tensor, nn


SCHEMA = "v6-masked-autoregressive-ppo-v1"


class ContractError(RuntimeError):
    """A counted failed attempt, never a silent fallback or extra rollout."""


class DecisionView(Protocol):
    """Public-only adapter; rebuilt from one observation at each opportunity.

    global_features() supplies the PRE-action critic snapshot. unbound_job_ids
    is oldest-unbound first (release time, stable ID). route_features uses order
    LOCAL, EDGE1, EDGE2, EDGE3 and legal_mask the virtual legal mask. virtual_commit
    must update public queue/byte features and masks for subsequent jobs only.
    finish merges bindings with the SAME frozen mature upload rule as rivals.
    """

    unbound_job_ids: Sequence[int]

    def global_features(self) -> Sequence[float]: ...
    def legal_mask(self, job_id: int) -> Sequence[bool]: ...
    def route_features(self, job_id: int, destination: int) -> Sequence[float]: ...
    def virtual_commit(self, job_id: int, destination: int) -> None: ...
    def finish(self) -> dict[str, Any]: ...


class PublicEnvironment(Protocol):
    """reset returns (public_observation, info); step invokes callback ONCE.

    Timing of the entire callback is measured before physical advancement by
    the environment, including feature building, sampling and serialization.
    step returns standard next_obs, reward, terminated, truncated, info.
    reward is trainer-only negative all-released-unfinished integral / N, in
    seconds. info.physics_microticks_delta counts actual internal ticks.
    """

    def reset(self, *, seed: int) -> tuple[dict[str, Any], dict[str, Any]]: ...
    def step(self, policy: Callable[[dict[str, Any]], dict[str, Any]]) -> tuple[
        dict[str, Any], float, bool, bool, dict[str, Any]
    ]: ...


@dataclass(frozen=True)
class PPOConfig:
    route_dim: int
    global_dim: int
    hidden_dim: int = 64
    learning_rate: float = 3e-4
    clip_ratio: float = 0.2
    gae_lambda: float = 0.95
    epochs: int = 4
    minibatch_size: int = 128
    episodes_per_update: int = 4
    value_coefficient: float = 0.5
    entropy_coefficient: float = 0.01
    max_gradient_norm: float = 0.5
    # Reward comes in objective seconds. This fixed public scale never adapts.
    reward_scale_seconds: float = 1.0

    def validate(self) -> None:
        if self.route_dim < 1 or self.global_dim < 1 or self.hidden_dim not in (32, 64):
            raise ContractError("invalid feature dimensions or hidden width")
        if min(self.epochs, self.minibatch_size, self.episodes_per_update) < 1:
            raise ContractError("invalid PPO collection/update size")
        positive = (self.learning_rate, self.clip_ratio, self.max_gradient_norm,
                    self.reward_scale_seconds)
        if not all(math.isfinite(v) and v > 0 for v in positive):
            raise ContractError("invalid positive hyperparameter")
        if not 0 <= self.gae_lambda <= 1 or not 0 < self.clip_ratio < 1:
            raise ContractError("invalid GAE/clipping parameter")
        if not all(math.isfinite(v) and v >= 0 for v in
                   (self.value_coefficient, self.entropy_coefficient)):
            raise ContractError("invalid loss coefficient")


def derived_seed(seed: int, tag: str, index: int = 0) -> int:
    data = f"{SCHEMA}/{seed}/{tag}/{index}".encode("ascii")
    return int.from_bytes(sha256(data).digest()[:8], "big") & ((1 << 63) - 1)


def _finite(tensor: Tensor, label: str) -> Tensor:
    if not bool(torch.isfinite(tensor).all()):
        raise ContractError(f"non-finite {label}")
    return tensor


def _features(values: Any, shape: tuple[int, ...], label: str) -> Tensor:
    tensor = torch.as_tensor(values, dtype=torch.float32, device="cpu").clone()
    if tuple(tensor.shape) != shape:
        raise ContractError(f"{label} shape {tuple(tensor.shape)} != {shape}")
    return _finite(tensor, label)


def _mlp(input_dim: int, width: int) -> nn.Sequential:
    return nn.Sequential(nn.Linear(input_dim, width), nn.Tanh(),
                         nn.Linear(width, width), nn.Tanh(), nn.Linear(width, 1))


class TorchActorCritic(nn.Module):
    """One shared route scorer; separate public-global value network, CPU only."""

    def __init__(self, config: PPOConfig, initialization_seed: int):
        super().__init__()
        config.validate()
        self.config = config
        self.policy_version = 0
        # Initialization has its own tagged stream and does not reseed physics.
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(derived_seed(initialization_seed, "initialization"))
            self.actor = _mlp(config.route_dim, config.hidden_dim)
            self.critic = _mlp(config.global_dim, config.hidden_dim)
            for net in (self.actor, self.critic):
                for layer in net:
                    if isinstance(layer, nn.Linear):
                        nn.init.orthogonal_(layer.weight, gain=math.sqrt(2))
                        nn.init.zeros_(layer.bias)
            nn.init.orthogonal_(self.actor[-1].weight, gain=0.01)
            nn.init.orthogonal_(self.critic[-1].weight, gain=1.0)
        self.cpu()

    def route_distribution(self, features: Tensor, legal: Tensor) -> torch.distributions.Categorical:
        if features.device.type != "cpu" or legal.device.type != "cpu":
            raise ContractError("CPU tensors required")
        if features.shape[-2:] != (4, self.config.route_dim) or legal.shape != features.shape[:-1]:
            raise ContractError("invalid factor feature/mask shape")
        if not bool(legal.any(dim=-1).all()):
            raise ContractError("all four destinations masked")
        logits = _finite(self.actor(features).squeeze(-1), "actor logits")
        return torch.distributions.Categorical(logits=logits.masked_fill(~legal, -torch.inf))

    def values(self, global_features: Tensor) -> Tensor:
        return _finite(self.critic(global_features).squeeze(-1), "critic values")


@dataclass
class DecisionRecord:
    global_features: Tensor
    route_features: Tensor
    legal: Tensor
    choices: Tensor
    old_log_probability: float
    old_value: float
    behavior_version: int

    @property
    def active(self) -> bool:
        return self.choices.numel() > 0


class FrozenInferencePolicy:
    """No reward/state/optimizer access; one public dict in, Kernel action out.

    The caller must create a fresh public builder per episode, and keep model
    parameters frozen until complete drain. Evaluation uses the same stochastic
    policy (no greedy/best-of-seed switch). Training records are public only.
    """

    def __init__(self, model: TorchActorCritic,
                 view_builder: Callable[[dict[str, Any]], DecisionView], action_seed: int):
        self.model = model
        self.view_builder = view_builder
        self.generator = torch.Generator(device="cpu").manual_seed(action_seed)
        self.last_record: DecisionRecord | None = None
        self.calls = 0

    @torch.no_grad()
    def __call__(self, observation: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(observation, dict):
            raise ContractError("policy input must be public dict")
        config = self.model.config
        view = self.view_builder(observation)
        global_features = _features(view.global_features(), (config.global_dim,), "global features")
        # Critic sees the frozen snapshot, never the chosen virtual prefix.
        value = float(self.model.values(global_features).item())
        jobs = list(view.unbound_job_ids)
        if len(jobs) != len(set(jobs)):
            raise ContractError("duplicate job in autoregressive ordering")
        route_rows, legal_rows, choices, bindings = [], [], [], []
        joint_log_probability = 0.0
        for job_id in jobs:
            routes = [view.route_features(job_id, destination) for destination in range(4)]
            feasible = view.legal_mask(job_id)
            features = _features(routes, (4, config.route_dim), "route features")
            legal = torch.as_tensor(feasible, dtype=torch.bool, device="cpu").clone()
            if tuple(legal.shape) != (4,):
                raise ContractError("exactly four destination masks required")
            distribution = self.model.route_distribution(features, legal)
            choice = torch.multinomial(distribution.probs, 1, generator=self.generator).squeeze(0)
            destination = int(choice.item())
            joint_log_probability += float(distribution.log_prob(choice).item())
            route_rows.append(features)
            legal_rows.append(legal)
            choices.append(destination)
            bindings.append({"job_id": int(job_id), "destination": destination})
            view.virtual_commit(job_id, destination)
        self.last_record = DecisionRecord(
            global_features=global_features,
            route_features=(torch.stack(route_rows) if jobs else
                            torch.empty((0, 4, config.route_dim), dtype=torch.float32)),
            legal=(torch.stack(legal_rows) if jobs else torch.empty((0, 4), dtype=torch.bool)),
            choices=torch.tensor(choices, dtype=torch.int64),
            old_log_probability=joint_log_probability, old_value=value,
            behavior_version=self.model.policy_version)
        self.calls += 1
        action = view.finish()
        if not isinstance(action, dict):
            raise ContractError("public finish must return action dict")
        if action.get("assignments") != bindings:
            raise ContractError("public finish changed sampled assignments")
        # Serialization/validation is inside the timed callback, not hidden.
        json.dumps(action, allow_nan=False, sort_keys=True, separators=(",", ":"))
        return action


@dataclass
class Transition:
    decision: DecisionRecord
    reward: float
    advantage: float = 0.0
    return_target: float = 0.0
    from_complete_episode: bool = False


@dataclass
class Counters:
    """Cumulative for this counted start; never reset between episodes/updates."""
    episode_starts: int = 0
    complete_episodes: int = 0
    environment_steps: int = 0
    successful_environment_steps: int = 0
    physics_microticks: int = 0
    policy_decisions: int = 0
    location_factors: int = 0
    nop_steps: int = 0
    rollout_batches: int = 0
    optimizer_step_attempts: int = 0
    optimizer_steps: int = 0
    policy_minibatches: int = 0
    completed_epochs: int = 0
    sample_presentations: int = 0
    unique_update_samples: int = 0


def complete_episode_targets(episode: Sequence[Transition], gae_lambda: float) -> None:
    """gamma=1 finite complete episode; lambda affects actor advantage only.

    Critic targets are exact undiscounted suffix returns. GAE(lambda=.95) is a
    declared biased low-variance advantage estimate when the critic is inexact.
    Terminal bootstrap is exactly zero; censored episodes never enter here.
    """
    advantage = suffix_return = next_value = 0.0
    for transition in reversed(episode):
        suffix_return += transition.reward
        delta = transition.reward + next_value - transition.decision.old_value
        advantage = delta + gae_lambda * advantage
        transition.return_target = suffix_return
        transition.advantage = advantage
        transition.from_complete_episode = True
        next_value = transition.decision.old_value


def evaluate_decisions(model: TorchActorCritic, decisions: Sequence[DecisionRecord]) -> tuple[Tensor, Tensor, Tensor]:
    """Teacher-force STORED public virtual prefixes, no simulator replay.

    Joint probability is a SUM of log probabilities, never an average per job.
    Entropy is summed conditional categorical entropy at sampled behavior
    prefixes: a usual practical surrogate, not exact new-policy joint entropy.
    Empty action batches have constant logprob=entropy=0 and critic value.
    """
    if not decisions:
        raise ContractError("empty PPO minibatch")
    globals_batch = torch.stack([decision.global_features for decision in decisions])
    values = model.values(globals_batch)
    indices = [i for i, decision in enumerate(decisions) if decision.active]
    log_probabilities = torch.zeros(len(decisions), dtype=torch.float32)
    entropies = torch.zeros_like(log_probabilities)
    if indices:
        features = torch.cat([decisions[i].route_features for i in indices])
        legal = torch.cat([decisions[i].legal for i in indices])
        choices = torch.cat([decisions[i].choices for i in indices])
        owners = torch.cat([torch.full((decisions[i].choices.numel(),), i, dtype=torch.int64)
                            for i in indices])
        distribution = model.route_distribution(features, legal)
        log_probabilities = log_probabilities.scatter_add(0, owners, distribution.log_prob(choices))
        entropies = entropies.scatter_add(0, owners, distribution.entropy())
    return _finite(log_probabilities, "joint log probabilities"), _finite(entropies, "entropy"), values


class PPOTrainer:
    """Complete-episode on-policy collection and Adam minibatch optimization.

    event_sink must durably append accounting events in the gated outer runner.
    It receives no authority to start more work; the runner enforces aggregate
    reservations, deadline and CPU/memory limits. No validation/evaluation calls
    or selection of a best checkpoint occur in this trainer.
    """

    def __init__(self, config: PPOConfig, initialization_seed: int,
                 event_sink: Callable[[dict[str, Any]], None]):
        config.validate()
        self.config = config
        self.initialization_seed = initialization_seed
        self.model = TorchActorCritic(config, initialization_seed)
        # Retain the actual initialized CPU tensors, not a reconstructed model
        # or outcome-dependent reference. No parameter changes during rollout.
        self._initial_parameters = {name: parameter.detach().clone()
                                    for name, parameter in self.model.named_parameters()}
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr=config.learning_rate,
                                          eps=1e-5, foreach=False)
        self.shuffle_rng = torch.Generator(device="cpu").manual_seed(
            derived_seed(initialization_seed, "minibatch-order"))
        self.event_sink = event_sink
        self.counters = Counters()
        self.curve: list[dict[str, Any]] = []
        self.update_log: list[dict[str, Any]] = []
        self.consumed_environment_seeds: list[int] = []
        self.last_action_rng_state: Tensor | None = None
        self._collecting = False
        self._pending: list[Transition] = []
        self._update_in_progress = False

    def _event(self, kind: str, **fields: Any) -> None:
        self.event_sink({"kind": kind, "schema": SCHEMA,
                         "counters": asdict(self.counters), **fields})

    def parameter_change_evidence(self) -> dict[str, Any]:
        """Actual current-minus-initial movement; no model forward or fitting."""
        sums = {"all": 0.0, "actor": 0.0, "critic": 0.0}
        maxima = {name: 0.0 for name in sums}
        count = 0
        finite = True
        for name, parameter in self.model.named_parameters():
            initial = self._initial_parameters[name]
            if initial.shape != parameter.shape:
                raise ContractError("initial parameter reference shape mismatch")
            difference = parameter.detach().to(torch.float64)-initial.to(torch.float64)
            count += parameter.numel()
            if not bool(torch.isfinite(difference).all()):
                finite = False
                continue
            square = float(difference.square().sum().item())
            maximum = float(difference.abs().max().item())
            group = name.split(".", 1)[0]
            for key in ("all", group):
                sums[key] += square
                maxima[key] = max(maxima[key], maximum)
        norms = {name: math.sqrt(value) for name, value in sums.items()}
        finite = finite and all(math.isfinite(value) for value in (*norms.values(), *maxima.values()))
        # Failed nonfinite updates still need an interruption checkpoint. Null
        # metrics explicitly deny finite evidence without hiding failed tensors.
        if not finite:
            norms = {key: None for key in norms}
            maxima = {key: None for key in maxima}
        return dict(reference="actual tensors before first optimizer step of this lineage",
            parameter_count=count, l2=norms["all"], max_absolute_delta=maxima["all"],
            actor_l2=norms["actor"], actor_max_absolute_delta=maxima["actor"],
            critic_l2=norms["critic"], critic_max_absolute_delta=maxima["critic"],
            optimizer_step_attempts=self.counters.optimizer_step_attempts,
            optimizer_steps=self.counters.optimizer_steps,
            finite=finite,
            finite_nonzero_change=finite and norms["all"] > 0 and maxima["all"] > 0)

    def collect_complete_episode(self, env: PublicEnvironment,
                                 view_builder: Callable[[dict[str, Any]], DecisionView],
                                 environment_seed: int, *, max_total_steps: int,
                                 max_episode_steps: int) -> list[Transition]:
        if self._collecting:
            raise ContractError("nested collection forbidden")
        if environment_seed in self.consumed_environment_seeds:
            raise ContractError("training environment seed reuse forbidden")
        if min(max_total_steps, max_episode_steps) < 1:
            raise ContractError("positive step caps required")
        self._collecting = True
        self.counters.episode_starts += 1
        self.consumed_environment_seeds.append(environment_seed)
        index = self.counters.episode_starts - 1
        self._event("episode_start", environment_seed=environment_seed, episode_index=index)
        policy = FrozenInferencePolicy(self.model, view_builder,
                                       derived_seed(self.initialization_seed, "training-actions", index))
        episode: list[Transition] = []
        self.model.eval()
        try:
            # Reward and info never enter policy, view builder or observation.
            env.reset(seed=environment_seed)
            for _ in range(max_episode_steps):
                if self.counters.environment_steps >= max_total_steps:
                    raise ContractError("interaction budget reached before full drain")
                self.counters.environment_steps += 1
                self._event("environment_step_attempt", environment_seed=environment_seed)
                previous_calls = policy.calls
                policy.last_record = None
                _, reward, terminated, truncated, info = env.step(policy)
                self.counters.successful_environment_steps += 1
                if policy.calls != previous_calls + 1 or policy.last_record is None:
                    raise ContractError("environment step must invoke public policy exactly once")
                if not math.isfinite(float(reward)) or float(reward) > 1e-9:
                    raise ContractError("reward must be finite nonpositive all-job flow increment")
                microticks = info.get("physics_microticks_delta")
                if not isinstance(microticks, int) or isinstance(microticks, bool) or microticks < 0:
                    raise ContractError("measured physics_microticks_delta required")
                self.counters.physics_microticks += microticks
                self.counters.policy_decisions += 1
                record = policy.last_record
                self.counters.location_factors += record.choices.numel()
                self.counters.nop_steps += int(not record.active)
                episode.append(Transition(record, float(reward) / self.config.reward_scale_seconds))
                self.last_action_rng_state = policy.generator.get_state()
                self._event("environment_step_complete", environment_seed=environment_seed,
                            episode_step=len(episode), terminated=bool(terminated), truncated=bool(truncated))
                if truncated:
                    raise ContractError("censored episode: no terminal bootstrap or training")
                if terminated:
                    if info.get("all_jobs_completed") is not True:
                        raise ContractError("termination must certify every required usable result")
                    complete_episode_targets(episode, self.config.gae_lambda)
                    self.counters.complete_episodes += 1
                    row = {"episode_index": index, "environment_seed": environment_seed,
                           "steps": len(episode), "return": sum(t.reward for t in episode),
                           "mean_flow_seconds": -sum(t.reward for t in episode) * self.config.reward_scale_seconds,
                           "environment_steps_total": self.counters.environment_steps,
                           "optimizer_steps_before_episode": self.counters.optimizer_steps}
                    self.curve.append(row)
                    self._event("episode_complete", curve=row)
                    return episode
            raise ContractError("episode step cap reached before full drain")
        finally:
            self._collecting = False

    def update(self, transitions: Sequence[Transition]) -> dict[str, Any]:
        if self._collecting:
            raise ContractError("weights must not change during an episode")
        if not transitions:
            raise ContractError("no complete-episode transitions for PPO")
        if any(not t.from_complete_episode or t.decision.behavior_version != self.model.policy_version
               for t in transitions):
            raise ContractError("incomplete or stale on-policy trajectory")
        self._update_in_progress = True
        config = self.config
        old_logp = torch.tensor([t.decision.old_log_probability for t in transitions])
        advantages = _finite(torch.tensor([t.advantage for t in transitions]), "advantages")
        returns = _finite(torch.tensor([t.return_target for t in transitions]), "returns")
        active = torch.tensor([t.decision.active for t in transitions], dtype=torch.bool)
        # This normalizes advantage, not the physical reward/objective. NOPs do
        # not influence actor normalization or acquire policy gradient.
        if bool(active.any()):
            selected = advantages[active]
            advantages[active] = (selected - selected.mean()) / selected.std(unbiased=False).clamp_min(1e-8)
        self.model.train()
        stats: list[tuple[float, float, float, float, float]] = []
        self.counters.rollout_batches += 1
        self.counters.unique_update_samples += len(transitions)
        for _ in range(config.epochs):
            order = torch.randperm(len(transitions), generator=self.shuffle_rng)
            for start in range(0, len(transitions), config.minibatch_size):
                ids = order[start:start + config.minibatch_size]
                records = [transitions[i].decision for i in ids.tolist()]
                new_logp, entropy, values = evaluate_decisions(self.model, records)
                chosen = active[ids]
                policy_loss = values.sum() * 0.0
                entropy_bonus = values.sum() * 0.0
                approximate_kl = clip_fraction = 0.0
                if bool(chosen.any()):
                    difference = new_logp[chosen] - old_logp[ids][chosen]
                    ratio = _finite(torch.exp(difference), "PPO probability ratio")
                    advantage = advantages[ids][chosen]
                    clipped = ratio.clamp(1 - config.clip_ratio, 1 + config.clip_ratio)
                    policy_loss = -torch.minimum(ratio * advantage, clipped * advantage).mean()
                    entropy_bonus = entropy[chosen].mean()
                    approximate_kl = float(((ratio - 1) - difference).mean().detach().item())
                    clip_fraction = float(((ratio - 1).abs() > config.clip_ratio).float().mean().item())
                    self.counters.policy_minibatches += 1
                value_loss = (values - returns[ids]).square().mean()
                loss = _finite(policy_loss + config.value_coefficient * value_loss -
                               config.entropy_coefficient * entropy_bonus, "PPO loss")
                self.optimizer.zero_grad(set_to_none=True)
                loss.backward()
                nn.utils.clip_grad_norm_(self.model.parameters(), config.max_gradient_norm,
                                         error_if_nonfinite=True)
                self.counters.optimizer_step_attempts += 1
                self._event("optimizer_step_attempt", minibatch_samples=len(records))
                self.optimizer.step()
                # A returned optimizer.step is real even if its resulting
                # parameters fail the following finite-value check.
                self.counters.optimizer_steps += 1
                self.counters.sample_presentations += len(records)
                for parameter in self.model.parameters():
                    _finite(parameter, "updated model parameter")
                stats.append((float(policy_loss.detach()), float(value_loss.detach()),
                              float(entropy_bonus.detach()), approximate_kl, clip_fraction))
                self._event("optimizer_step", minibatch_samples=len(records))
            self.counters.completed_epochs += 1
        means = [sum(row[i] for row in stats) / len(stats) for i in range(5)]
        result = dict(zip(("policy_loss", "value_loss", "conditional_entropy",
                           "approximate_kl", "clip_fraction"), means))
        result.update({"rollout_batch": self.counters.rollout_batches,
                       "unique_samples": len(transitions), "active_samples": int(active.sum()),
                       "optimizer_steps_total": self.counters.optimizer_steps,
                       "parameter_change": self.parameter_change_evidence()})
        self.update_log.append(result)
        self._event("ppo_update_complete", update=result)
        self.model.eval()
        self.model.policy_version += 1
        self._update_in_progress = False
        return result

    def train(self, env: PublicEnvironment, view_builder_factory: Callable[[], Callable],
              environment_seeds: Sequence[int], *, max_total_steps: int,
              max_episode_steps: int) -> None:
        """Fixed preapproved episode list; final batch includes any remainder.

        No auto-resampling on failure, checkpoints/tests inside collection,
        outcome-based stopping or hidden environment instantiation occurs.
        """
        seeds = list(environment_seeds)
        if not seeds or len(seeds) != len(set(seeds)):
            raise ContractError("nonempty distinct predeclared seed schedule required")
        if self._pending:
            raise ContractError("unconsumed on-policy rollout exists")
        for i, seed in enumerate(seeds):
            episode = self.collect_complete_episode(
                env, view_builder_factory(), seed, max_total_steps=max_total_steps,
                max_episode_steps=max_episode_steps)
            self._pending.extend(episode)
            if (i + 1) % self.config.episodes_per_update == 0 or i == len(seeds) - 1:
                self.update(self._pending)
                self._pending.clear()

    def save_checkpoint(self, path: str | Path, lineage: Mapping[str, Any], *, final: bool,
                        evidence_only: bool = False) -> str:
        """Final checkpoint or interruption evidence; never a best-test selector.

        Only episode/update boundaries with no unconsumed on-policy data are
        resumable. A failed/censored launch must remain failed in outer ledger.
        """
        required = {"source_sha256", "config_sha256", "feature_sha256", "data_sha256",
                    "seed_schedule_sha256", "run_id"}
        if not required <= set(lineage):
            raise ContractError("checkpoint missing approved lineage")
        boundary = not (self._collecting or self._pending or self._update_in_progress)
        if not boundary and not evidence_only:
            raise ContractError("checkpoint requires completed PPO batch boundary")
        if evidence_only and final:
            raise ContractError("interruption evidence cannot be a final checkpoint")
        if final and self.counters.episode_starts != self.counters.complete_episodes:
            raise ContractError("failed/incomplete launch cannot produce final checkpoint")
        change = self.parameter_change_evidence()
        if final and (self.counters.optimizer_steps < 1 or not change["finite_nonzero_change"]):
            raise ContractError("final trained checkpoint requires genuine updates and nonzero parameter movement")
        # JSON validation rejects Python objects that would defeat weights-only load.
        metadata = json.loads(json.dumps(dict(lineage), allow_nan=False, sort_keys=True))
        payload = {"schema": SCHEMA, "config": asdict(self.config), "lineage": metadata,
                   "initialization_seed": self.initialization_seed,
                   "policy_version": self.model.policy_version,
                   "model": self.model.state_dict(), "optimizer": self.optimizer.state_dict(),
                   "initial_parameters": self._initial_parameters,
                   "parameter_change": change,
                   "shuffle_rng": self.shuffle_rng.get_state(),
                   "last_action_rng": self.last_action_rng_state,
                   "torch_rng": torch.random.get_rng_state(),
                   "counters": asdict(self.counters), "curve": self.curve,
                   "update_log": self.update_log,
                   "consumed_environment_seeds": self.consumed_environment_seeds,
                   "final_fixed_checkpoint": bool(final), "validation_evaluations": 0,
                   "resumable_at_update_boundary": bool(boundary and not evidence_only),
                   "interruption_evidence_only": bool(evidence_only),
                   "unconsumed_complete_transitions": len(self._pending),
                   "update_was_in_progress": bool(self._update_in_progress),
                   "package_version": str(torch.__version__)}
        destination = Path(path)
        temporary = destination.with_name(destination.name + ".tmp")
        with temporary.open("xb") as handle:
            torch.save(payload, handle)
            handle.flush()
            os.fsync(handle.fileno())
        # Atomic exclusive publication: existing evidence is never overwritten.
        os.link(temporary, destination)
        temporary.unlink()
        directory_fd = os.open(str(destination.parent), os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
        # Outer immutable artifact registry owns final-path registration.
        digest = sha256(destination.read_bytes()).hexdigest()
        self._event("checkpoint_written", path=str(destination), sha256=digest, final=bool(final),
                    parameter_change=change)
        return digest


def load_frozen_policy(path: str | Path, *, expected_sha256: str,
                       expected_lineage: Mapping[str, Any], view_builder: Callable,
                       evaluation_seed: int) -> FrozenInferencePolicy:
    """Read reviewed CPU weights with weights_only=True; no optimizer fitting."""
    checkpoint_path = Path(path)
    if sha256(checkpoint_path.read_bytes()).hexdigest() != expected_sha256:
        raise ContractError("checkpoint hash mismatch")
    payload = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    if payload.get("schema") != SCHEMA or payload.get("final_fixed_checkpoint") is not True:
        raise ContractError("only final fixed reviewed checkpoint can be evaluated")
    if any(payload["lineage"].get(k) != v for k, v in expected_lineage.items()):
        raise ContractError("checkpoint provenance mismatch")
    model = TorchActorCritic(PPOConfig(**payload["config"]), payload["initialization_seed"])
    model.load_state_dict(payload["model"], strict=True)
    model.policy_version = payload["policy_version"]
    for parameter in model.parameters():
        _finite(parameter, "loaded parameter")
        parameter.requires_grad_(False)
    model.eval()
    return FrozenInferencePolicy(model, view_builder,
                                 derived_seed(evaluation_seed, "evaluation-actions"))


def restore_trainer(path: str | Path, *, expected_sha256: str,
                    expected_lineage: Mapping[str, Any],
                    event_sink: Callable[[dict[str, Any]], None]) -> PPOTrainer:
    """Restore a reviewed update-boundary checkpoint in a NEW counted start.

    No physical episode is replayed. Resumption requires an externally approved
    remaining seed schedule; a failed/censored launch is never silently reset.
    """
    checkpoint_path = Path(path)
    if sha256(checkpoint_path.read_bytes()).hexdigest() != expected_sha256:
        raise ContractError("checkpoint hash mismatch")
    payload = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    if payload.get("schema") != SCHEMA or payload.get("resumable_at_update_boundary") is not True:
        raise ContractError("checkpoint is not resumable update-boundary evidence")
    if any(payload["lineage"].get(k) != v for k, v in expected_lineage.items()):
        raise ContractError("checkpoint provenance mismatch")
    trainer = PPOTrainer(PPOConfig(**payload["config"]), payload["initialization_seed"], event_sink)
    trainer.model.load_state_dict(payload["model"], strict=True)
    trainer.model.policy_version = payload["policy_version"]
    trainer.optimizer.load_state_dict(payload["optimizer"])
    trainer.shuffle_rng.set_state(payload["shuffle_rng"])
    trainer.last_action_rng_state = payload["last_action_rng"]
    trainer.counters = Counters(**payload["counters"])
    trainer._initial_parameters = {name: tensor.detach().clone()
                                   for name, tensor in payload["initial_parameters"].items()}
    if not trainer.parameter_change_evidence()["finite"]:
        raise ContractError("restored parameter-change reference is nonfinite")
    trainer.curve = list(payload["curve"])
    trainer.update_log = list(payload["update_log"])
    trainer.consumed_environment_seeds = list(payload["consumed_environment_seeds"])
    torch.random.set_rng_state(payload["torch_rng"])
    for parameter in trainer.model.parameters():
        _finite(parameter, "restored parameter")
    trainer.model.eval()
    trainer._event("trainer_restored", ancestor_sha256=expected_sha256)
    return trainer
