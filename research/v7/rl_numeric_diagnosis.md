# Independent V7 RL numeric diagnosis

Author scope: independent RL Scientist; read-only source and existing trained-artifact analysis, 2026-12-06. No training, new environment episode, forward pass, gradient, install, GPU, runtime/source mutation, or approval. This report is the only written artifact. The method author's D science revision remains unconsumed pending independent Director/reviewer decision; this report does not authorize a run.

## Source and checkpoint checks

Read AGENTS.md; methods/v7_route_d_model.py; methods/v7_route_d_training.py; scripts/v7_route_d_entry.py; configs/v7/learning_target_V7_D_C1_PREFIX12_SEED1.json. No sealed/reserved payloads read. Read only own target files under authorized server project /luot/luotao/Offloading_TMC_Research, results/v7/raw/V7_D_C1_PREFIX12_SEED1/target. SSH used the supplied key path without reading or exposing its contents. The running process/runner was not queried or changed.

Remote model SHA256 8be5456c5fc7ef74d636f9cfb73f3c560cd4b85b93eac0b8661ccd3ca7609ad6 and training SHA256 c832806a826ab3ab06b2952f52fcd2a75b32fc925d27502a553e99491c4c574b match the input seals. Remote target-config SHA256 59fa062890ae1d83eb3fb9da57616fe74958399e8eac0ecb887ea92db076183e. Director supplied outer source identity e0915e29d9438c1660d17146d720c34ae735060ef167f1d311b84d618cfd77a8; I did not recompute that outer manifest. The checkpoint was read once into bytes, hashed, then deserialized from those exact bytes using existing .venv_v7 CPU torch and weights_only=True. SSH transport plus own-project provenance establishes its origin for this diagnostic; this checksum is not an independently presealed evaluation artifact gate.

Checkpoint SHA256 3739218f38bc98bb98d8db90916588ad5d24c03d8937e3aec796fdded3ee27fb, 366747 bytes; stage prefix_complete, completed_episodes=12, model_seed=7308001, config_hash=8c74d305b1c352535b998374bf5198706302907ba5f4e530778f6b429f06626a. Target result reports PREFIX_COMPLETE, error=null, incomplete_advance_accounting=false, 18792 learning/environment steps, 2400 location actions, 0 ordinary evaluations and 0 counterfactual branches. Progress ends with stop/PREFIX_COMPLETE. Its final training-local partial CPU is 1445.112966078 seconds; this is not a whole descendant/runner receipt.

## Recorded learning checks

| Episode | Application/rho in fixed schedule | Exact reward converted to model ms |
|---|---|---:|
| 1 | MOBILENET/.2 | -573.725 |
| 2 | MOBILENET/.6 | -1005.800 |
| 3 | MOBILENET/.9 | -992.135 |
| 4 | GRAY/.2 | -11951.555 |
| 5 | GRAY/.6 | -13365.440 |
| 6 | GRAY/.9 | -12782.040 |
| 7 | MOBILENET/.2 | -492.365 |
| 8 | MOBILENET/.6 | -792.115 |
| 9 | MOBILENET/.9 | -973.270 |
| 10 | GRAY/.2 | -12379.620 |
| 11 | GRAY/.6 | -10331.215 |
| 12 | GRAY/.9 | -13897.825 |

These are stochastic training returns on different worlds, not greedy actor evaluation, paired teacher comparisons or independent confirmation. They do not show monotonic improvement, and neither prove a learning trend nor establish RL invalidity. Twelve episodes are 5% of the declared 240 episode source design; a sensible finite learning assessment needs a predeclared resource-bounded continuation and independent actor-only comparisons, not an assertion that either twelve or 240 guarantees convergence. No full-240 launch or alteration is proposed by this report.

Final counters: BC actor updates=60, BC nonforced-head visits=32850; PPO actor updates=critic updates=620; valid transitions=18674; route heads=2400, upload heads=18792, forced heads=133, nonforced heads=21059. Clip observations=64/74696=0.08568%; accumulated nonnegative joint-ratio KL estimator divided by observations=0.00020327. These are training-update aggregates, not true KL guarantees or full policy-distribution comparisons. Low clipping is consistent with small update motion; it does not certify sufficient learning. Proposed upload changes=18265/18792=97.20%; those include starts/switches/pauses/resumes, so cannot be interpreted as pure harmful switching without trajectory evidence.

## Critic conditioning check

PublicCritic at model lines 262–265 is Linear(128,32), Tanh, Linear(32,1), acting on detached actor context. Its final linear layer is unbounded over parameter choices. At fixed checkpoint weights, however, tanh coordinates satisfy |h_i|<=1, hence for every possible context:

    |V(context)| <= |b| + sum_i |w_i|
                 = 0.09629926085472107 + 9.486850634217262
                 = 9.583149895071983 ms.

This is an algebraic bound, requiring no forward/gradient calls. The observed Gray initial Monte Carlo targets are 1078–1450 times its final output bound. Each complete episode's first record receives the full return (training lines 145–166); thus these large targets really enter the raw critic loss. For example a target -13897.825 has absolute residual at least 13888.24185 against this final checkpoint, irrespective of context. This is a current scale mismatch and weak baseline-range certificate; it is not an architectural impossibility or an actual per-record MSE distribution. No old-value tensors or minibatch gradient norms are retained in progress, so saturation, explained variance, gradient-clip frequency and exact causal damage remain unmeasured.

Training lines 244–283 standardize actor advantages within each complete episode, but fit the critic to raw return milliseconds with coefficient .5, lr .0003 and separately clipped norm .5. A large raw critic loss does not swamp actor gradients directly: the critic detaches context and has a separate optimizer/backward/clip. Adam and norm clipping also mean a large target need not produce a proportionally large parameter step. The issue is finite-budget value fitting and variance reduction, not a proof of numerical explosion. Context is learned by the actor and can drift; this is a further possible critic difficulty, not an isolated finding.

## Exploration, BC and credit checks

Exploration remains plausible. Collection samples legal categorical actions; actor-only evaluation is greedy. BC cross-entropy training never guarantees sharply concentrated teacher probability. Even a greedy BC policy that imitates the teacher well may sample many expensive offloading or pause choices across a long episode. The reported approximately 20 ms Gray teacher reference was supplied in the task and not independently remeasured here; no matched greedy BC/PPO evaluation can be inferred from these training returns.

BC underfit remains unresolved. Sixty updates and 32850 head-visits are real optimization, but there is no recorded per-head CE, teacher top-1 agreement, teacher probability or heldout CE. Update count alone establishes neither sufficient imitation nor underfit. Cheapest resolving evidence is read-only inference on existing public teacher tensors and bc_only_actor, reporting route and nonforced-upload CE/accuracy/probability separately with exact hashes and CPU accounting. This report did not perform that forward computation. Existing heldout teacher evidence must retain split discipline; no extra parent episodes are needed to answer fitting error.

Credit is delayed and high-variance rather than strictly sparse reward: simulator stepping returns exact negative holding increment divided by jobs, and training aggregates all holding intervals into preceding macro decisions. Gamma=lambda=1 produces complete Monte Carlo returns; route decisions may occur long before their outcomes. Many upload decisions and comparatively few route heads share one joint log probability and normalized return advantage. That is a valid joint-policy estimator, but does not imply equally easy credit for both heads. A weak critic reduces variance-control capacity. Critic unit conditioning can address fitting scale, not prove it solves long-horizon credit, stochastic exploration or BC quality. No offloading bonus, selected-action labels, reward shaping, shortened horizon, action changes, physics change or hyperparameter sweep is justified by this evidence.

## One bounded Drev1 candidate for independent review

Scientific recommendation: consider critic-only fixed SI unit reparameterization, milliseconds to seconds (S=1000 ms/s), as the single Drev1 numeric-conditioning candidate. This is a source proposal specification, not approved code/config, and not a consumed revision. No adaptive scheme, empirical scale selection or hypergrid. Mature PPO/value normalization is acceptable as a research baseline and makes no algorithmic-originality claim.

Precise contract if independently accepted:

1. Keep all Fraction environment holding rewards, return aggregation, objective reporting and actor advantages in original ms. Keep actor architecture/features/legal actions, BC dataset/order/epochs/batches, PPO epochs/batches/lr/clip/entropy/value coefficient/gradient clip, seeds, physics and data unchanged.
2. Let the existing critic scalar network produce u in seconds and expose physical V_ms=S*u at collection. Stored old_value remains milliseconds. The actor formula remains exactly (G_ms-old_value_ms-mean_ms)/std_ms.
3. Fit only the critic with .5*mean((u-G_ms/S)^2). Apply unchanged separate critic Adam lr and clip to this normalized loss. This intentionally changes critic optimization conditioning; it is not numerically identical training and must be declared as a revision.
4. To preserve initial physical predictions at matched seed, deterministically divide the freshly initialized final critic weight and bias by S before training. Then S*u_initial equals the old initial critic in real arithmetic. This is the coordinate reparameterization associated with the explicit unit change, not a new learned initialization heuristic. Retain fresh critic optimizer construction. Do not silently reinterpret a raw-ms checkpoint or resume old optimizer moments under the new unit convention.
5. Seal scale/unit metadata in config and checkpoint and reject cross-unit resume. Actor-only exported inference has no critic or scale dependency. Exact source/config gates need independent review before any experiment; comparison against unchanged D0 must preserve all recorded negative evidence and honest starts/CPU/steps.

Changing loss units can make finite fitting easier but guarantees no performance benefit. S=1000 is the fixed seconds conversion, not tuned from Gray scores. A mixed workload may still be hard after conversion; there is no proposed scale search or subsequent numeric revision here. The Director should decide whether to retain D0 continuation as a baseline, consume Drev1, or defer until existing BC/actor diagnostics are inspected. I cannot approve my own proposal.

## Primary-source grounding and access

1. Schulman et al., Proximal Policy Optimization Algorithms (2017), [primary paper](https://arxiv.org/pdf/1707.06347). PARTIAL_FULL_TEXT: PDF pp.1–6, especially pp.4–5 equation9 value squared error, equations10–12 advantage estimation and Algorithm1 finite sample/update alternation. Supports the standard PPO interpretation; does not guarantee convergence within this application's budget.
2. van Hasselt et al., Learning values across many orders of magnitude (NeurIPS2016), [primary paper](https://proceedings.neurips.cc/paper/2016/file/5227b6aaf294f5f027273aebf16015f2-Paper.pdf). PARTIAL_FULL_TEXT: pp.1–4, especially pp.1–3 on scale dependence, reward clipping changing objectives, and normalized value targets with inverse output transformation. Supports separating value conditioning from objective changes. The proposed fixed SI conversion is simpler than PopArt and is not claimed to implement its adaptive/output-preservation algorithm.
3. Huang et al., The 37 Implementation Details of Proximal Policy Optimization (ICLR Blog Track2022), [authors' primary reproduction report/code analysis](https://iclr-blog-track.cleanrl.dev/2022/03/25/ppo-implementation-details/). PARTIAL_FULL_TEXT: sections Background; 13 Core Implementation Details items5–13; robotics items6–9 (web lines163–200 and404–415). Distinguishes advantage normalization, value loss, gradient clipping, reward scaling and reward clipping. The authors reproduce benchmark implementations; those findings motivate a diagnostic, not a universal claim that a given setting succeeds here.

No secondary summary is used as technical evidence. No claims about offloading novelty follow from these RL papers.

## Administration and resource accounting

No new physical experiments, learning starts, episodes, counterfactuals, environment interactions, forwards or backwards were performed. Remote numeric inspection used one CPU thread via existing environment; OMP/MKL/OpenBLAS caps were1. Remote checkpoint process CPU reported2.207283735 seconds, wall4.182992910 seconds, peakRSS208404 KiB; remote prior read/hash process CPU0.082790339 seconds, peakRSS20488 KiB. Thus observed remote process CPU subtotal=2.290074074 seconds, excluding SSH/server shell and final process teardown. Local derived-arithmetic process CPU0.021366 seconds (inner arithmetic8 microseconds); local SSH /usr/bin/time rounded user totals .02+.02+.02 seconds, with sys .00 each. Two failed preliminary inspections incurred rounded local0 CPU and nonzero wall; one connection sandbox denial, then remote /usr/bin/time absent. No fake-zero CPU inference is made from those rounded figures. Source-reading shell commands were not fully metered; provider/web/tool CPU is unmetered. These are partial administration quantities, not training receipts or aggregate exact CPU. The Director must add measured administrative work without double-counting the already running training process. No source, runner, target record, process or other-project files were modified.
