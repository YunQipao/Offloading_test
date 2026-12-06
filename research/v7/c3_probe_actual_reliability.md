# C3 actual12episode probe reliability — Reviewer B

## Raw execution and resource accounting

**PASS for the real C3 prefix and clean12episode checkpoint. GO to prepare an exact same-configuration resource continuation to absolute100 (88new episodes), retaining240 as the intended logical horizon. This report does not itself release that continuation.** Twelve episodes are5% of240 and are insufficient training-scale or convergence evidence.

Actual receipt V7_D_C3_PREFIX12_SEED1 is SUCCEEDED/exit0 with target PREFIX_COMPLETE, no timeout/parent/result error, no unknown/in-flight tail, final20754attempts=20754completed advances. Independently re-read ordered register/complete pairs and FINAL, matching receipt/result counters. Resources: target CPU1657.410871s, runner CPU0.963798201s, wall1717.455560601s, RSS685858816bytes, disk59230650bytes; within2400CPU/3600wall/2GiB and30000steps. Charge0ordinary/0CF/1training start, same already counted C3 logical configuration; this is real training, separate from the synthetic C3 audit.

All actual source-manifest bytes and configuration input hashes match MF538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081. Logical hash346d46f39c03f7e16aa68f9d763e4bfb41cce8c837cfa4c9cba1c57ea4ae19dc, seed7308101/replica0, fresh-source lineage and unit1000ms are consistent across result, checkpoint and exports. Result SHA256264c2527f43e4dd500b8d142b0c3806bef464399c56be7ace174fdd04d4ec54f; progress SHA256d19a717f0401321982e5fe2a93c35f9f635bb9365dcccdf2959c1c9a9b34ad44.

## Actual persisted rollout evidence

All12gzip files independently match their manifest SHA256 and progress evidence. Each has metadata, exactly its declared macro rows, and complete footer with unchanged actor/critic and RNG, no observer gradient update. Total20754macro decisions,2400route heads plus20754upload heads,126forced+23028nonforced=23154heads;20641actor-valid macros. Source inspection locates observer after complete exact MC construction and before original PPO. Runtime footer assertions support purity without inventing an independently rerun model test.

For every recorded decision, independently verified exact rational reward sum and backward suffix return, total episode reward against progress, MC float conversion, raw advantage=MC_return-old_value, valid-record mean/population variance and normalized advantage. MC, old_value and raw advantage remain milliseconds; normalization is dimensionless. All200required jobs are identified by each complete episode metadata, with no censored-bootstrap episode. This bundle retains complete-episode training/observer assertions and reward counters, not a separate per-job physical artifact for each episode; no nonexistent per-job recomputation is claimed.

Every head's chosen index is legal under its retained mask, masked probabilities are0, probabilities sum to1, chosen probability/log-probability and entropy agree numerically. Forced status agrees with singleton support and policy-gradient eligibility. Summed conditional log probabilities/entropies agree with stored joint values and preupdate replay. Every recorded route job/destination and upload choice ID reconstructs the proposed wire action exactly; IDs remain observer metadata under the reviewed schema, not NN embeddings. This checks joint-policy semantics using retained numbers, without a new NN forward.

Actual commits distinguish proposals from effects:20747committed callbacks,7terminal callbacks uncommitted; all7occur at their episode's last macro. Among committed callbacks,49upload proposals change under fresh late validation,0routing changes. Such stale uploads and terminal proposals remain in the causal action/reward record; they are not evidence of successful payload delivery.20700validated actions equal proposals (including2uncommitted terminal no-op actions). Receipt20541non-None upload proposals is a proposal count. These distinctions prevent conflating positions, optimizer samples, commits and physical airtime.

## Data separation, real updates and exports

Teacher transform lineage is exactly FIT01–12,1407paid public macro rows; all12public-stream hashes independently match. Inert teacher tensor payload declares12completed parent episodes, AVG_EFT/M0, same schema/enrollment hash,1407records,0new data episodes/labels/CF. No SIGNAL parent enters it. Independently reconstructed public training-pool order: replica0 uses cell indices2/3 across six app×rho cells, exactly matching all12episode-start enrollments and rollout metadata. Teacher indices0/1, validation/development-signal enrollments and later replicas remain excluded from these PPO visits. No sealed payload was accessed.

BC60updates agrees10epochs×ceil(1407/256); logged32850nonforced-head visits. PPO676actor and676critic updates independently agree sum over episodes of4×ceil(actual macro count/128).82564ratio observations=4×20641actor-valid macros;74clip observations and accumulated joint KL21.1813854128 are diagnostics, not proof of useful learning or exact KL.

Used a restricted stdlib ZIP/data-only pickle reader permitting only OrderedDict, inert tensor/storage reconstruction and explicit Float/Byte/Bool storage tags. No torch/model import or deserialization of executable model classes. All32actor parameter tensors are finite and changed from genuine BC-only export; final PPO actor equals checkpoint actor tensor-for-tensor. Critic tensors and Adam states are finite. Critic Adam step676for all4parameter states; actor states have24at676 and8at337, consistent with conditionally used branches rather than an invented requirement that every parameter receive every minibatch. These actual changes and optimizer state strengthen recorded update evidence; they do not establish efficacy.

Checkpoint contains clean completed_episodes12, stage prefix_complete, unit1000, original240horizon, matching schema/config/enrollment/seed/replica/counters, both optimizer states, sampler/global Torch RNG states (5056bytes each) and Python shuffle RNG state. Original resume path restores these, rejects wrong identity/unit/unclean stages and advances the absolute boundary; BC is skipped on resume. This is a structurally complete owned clean checkpoint, not an actual88episode continuation test.

Artifact SHA256:

- checkpoint: 279daddabfeb1fa4e1876ce160b63a9c59c2c74ef5ec04c7a70c3070b83c7142
- BC-only actor: 0caad1f16d9390e35b6ffb505407d587823de7ff3aa094b87409a865e4409332
- PPO actor: 939b3afffd15cbdf96bc616e3d9861873edae33d36dd55d88f1ba78571e77aee
- teacher tensors: b84b5ca413cd2d96e42ded6286042da47f168ffa06327ff1d6d2fa9d82d1948f

The final critic's fixed-weight Tanh/L1 bound, including×1000physical conversion, is5083.859473467ms; largest logged absolute old value grows from0.248701ms in episode1 to4777.685059ms in episode12. This confirms materially different physical value scale from D0's fixed-checkpoint9.58ms bound, not calibrated value accuracy or a causal performance explanation. Fixed-point parameter bounds do not cap future trainable weights.

## Training scale and continuation scope

Ordered training J values (ms) are596.475,1742.780,1666.175,16176.680,16720.700,16278.295,640.900,1621.385,1830.985,15939.205,13527.800,12127.010. They come from changing stochastic policies and different fixed training worlds; neither these12values nor comparison against D0constitutes matched evaluation, convergence or a positive contribution. Retain expensive/poor Gray episodes. No retuning, reward shaping, new architecture or further numerical rescue is authorized; Drev1/1remains spent.

A first-rate projection gives88additional episodes≈12154.346387target CPU seconds and152196advances;240total≈33148.217420CPU seconds and415080advances. These are extrapolations across changing policies/worlds, not guaranteed bounds. Preparing absolute100is reasonable within the original4h-per-call CPU ceiling and full global budget, but the exact next finite CPU/wall/step allocation must independently fit current measured/reserved usage, ongoing label allocations, deadline and180ordinary/43200CPU/750000steps confirmation reserves. Full label-stage caps plus this projected single240copy appear compatible with the3m aggregate, but actual remaining budget at activation controls. Do not confuse the logical240horizon with execution authorization for all240now.

Next exact seal must bind this precise clean checkpoint digest, source MF538157, same C3 config/seed/replica/enrollment, absolute stop100 (not100new episodes), local new-interaction budget and1additional start/0newconfigs/0ordinary/0CF. Preserve existing source; launch only when no active/unresolved task and existing runner gates permit. Require88new completed episode records and cumulative100checkpoint counters, no BC rerun, no replay of the first12, no performance-selected stopping. Later absolute120/200/240chunks need their own affordability/exact launch decisions; intention remains240when feasible. The ongoing19label dispatcher was not touched.

## Review administration

Explicitly measured partial own-process CPU from successful stdlib inspections totals2.769794s before this report-writing command; its additional measured prewrite CPU is reported in tool output. This excludes initial read/hash commands, a failed auxiliary inspection, shell/tool/provider/import/teardown CPU and final write, so it is a partial administration quantity, not comprehensive cost or target CPU. Root should charge the measured administration once without double-counting training/runner receipts. No target/physics/NN forward/backward, source/raw/ledger edit or active-process action occurred; only this report was written in the repository.
