# Actual Drev1 C3 240-episode training: descriptive administration

Read all actual episode_started/episode_complete records from PREFIX12, TO100, TO120, TO200 and TO240 local progress.jsonl before interpretation. The completed ordinals are exactly 1–240 once each, with enrolled application/rho/seed, exact reward numerator/denominator, cumulative counters, counter differences and partial episode CPU preserved in work/v7_learning_proposals/matrix_analysis/TRAINING_CURVES240.json. Five successful receipts retain source538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081; the last target is COMPLETE at240, preceding targets PREFIX_COMPLETE. No model loading/forward/update, physics, new episode or server access occurred. No sealed confirmation read.

## Recorded trajectory and windows

The figure figures/v7/d_training240.png (also SVG) shows every one of the240 exact stochastic training observations without interpolation/smoothing, colored by application and rho. Its log axis makes large early Gray costs visible alongside MobileNet. A separate panel shows only the six actually known greedy FIXED checkpoint evaluations at100 and200. The plotted training worlds change by episode and the actor changes during training; these are descriptive observations of one model seed, not repeated independent estimates of one stationary policy.

| Actual episode window | MN/.2 mean J ms | MN/.6 | MN/.9 | Gray/.2 | Gray/.6 | Gray/.9 |
|---|---:|---:|---:|---:|---:|---:|
|1–12|618.688|1682.083|1748.580|16057.943|15124.250|14202.653|
|13–100|427.872|1219.017|1390.181|13887.098|14033.815|14361.243|
|101–120|220.735|653.940|869.473|6713.422|7157.778|7861.906|
|121–200|132.794|154.590|213.088|573.495|342.784|380.985|
|201–240|94.562|94.871|95.778|26.834|27.277|50.364|

Counts differ across windows/cells (all exact n/min/median/max are in JSON); these means cannot be interpreted as paired causal improvements across fixed worlds. Late Gray/.9 still ranges20.805–133.895ms over seven distinct training episodes. Late MobileNet cells range93.590–97.885ms across nineteen episodes. These trajectories show markedly lower recorded stochastic training cost later, with residual Gray variation. They do not establish convergence, a confidence interval, generalization, an advantage over BC or mature controls, or a scientific GO.

## Known greedy evaluations and interpretation boundary

| Known checkpoint | MN/.6 J ms | MN/.9 J ms | Gray/.9 J ms |
|---|---:|---:|---:|
|100|95.515|94.930|21.080|
|200|95.515|94.930|21.080|

Each column uses the same known validation seed across checkpoints. Greedy evaluations are numerically unchanged from100 to200 while stochastic training costs drop substantially. This is compatible with changed action probabilities under an unchanged greedy choice; the plot alone cannot certify that mechanism or actor equality. Exact raw decisions and mature/BC challenges in the finite matrix are needed. No240 greedy values are invented from training rewards; the ongoing matrix provides those independently. These validation worlds are known development evidence, not untouched confirmation.

## BC, interaction and cost accounting

The cumulative BC counter is32850 repeated nonforced-head exposures across10 epochs, corresponding to3285 unique teacher labels, not32850 new labels or newly simulated branches. The actual teacher transform records1407 macro rows from12 existing teacher parents and zero new labels/physical episodes. behavioral_clone code separately averages route losses and upload losses, then averages the nonempty group means. Therefore group counts alone cannot imply proportional BC loss influence or prove upload dominates optimization. Ten epochs,60 actor updates and32850 exposures are distinct quantities; cumulative chunk counters are not summed again.

The five physical chunks sum to234001 environment advances, equal to the final cumulative public_advances; final location_heads48000 correspond to240×200 jobs. Final cumulative actor_valid_transitions228825, PPO actor updates7815 and critic updates7816 are retained once. Receipt target CPU totals17622.329602seconds and runner CPU9.210092461seconds across these five chunks, with summed wall18288.088236032seconds. These are measured scoped costs for this chain, not marginal per-episode runtime predictions; tool/provider/import and other unmetered costs remain separate. No new ordinary evaluation or training charge is implied by this local administration.

The authoring/render script is retained as work/v7_learning_proposals/matrix_analysis/d_training240_admin.py. Initial measured partial administration processCPU was0.313935seconds; after visual inspection found overlapping MN greedy labels, a second complete read/render used0.31736699999999995seconds after imports through plotting and result construction, excluding startup/imports/final JSON write/tool/provider/other session CPU. Matplotlib used a temporary font-cache directory because the default user cache was not writable. No whole-session zero or complete administration CPU measurement is claimed. Figures were rendered with standard Matplotlib only; the first render was visually inspected and label offsets corrected. Root may inspect the final figures before user-facing delivery.
