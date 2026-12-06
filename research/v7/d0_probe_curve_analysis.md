# D0 PREFIX12 raw learning-curve analysis

Scope: 2026-12-06, read-only existing progress.jsonl and result.json, Python standard-library JSON parsing and arithmetic only. No Torch, model loading, forward pass, training, physical episode, method change, sealed/reserved read, ledger change or self-approval.

## Raw-record checks

progress.jsonl SHA256: 00b60ca6f761b72f68bb0416f9b42ee78455279a5ef86de5cb509af66e5b4bc0.
result.json SHA256: 8e6c71159065a14c25b98dd5b3783d16fe1b34eb32d7a70acca76d1e9582ab46.

Source directory: results/v7/raw/V7_D_C1_PREFIX12_SEED1/target/. Progress has one start, twelve episode_started, twelve episode_complete and one final stop/PREFIX_COMPLETE. result.status=PREFIX_COMPLETE, error=null, incomplete_advance_accounting=false. model_seed=7308001, replica=0, logical_configuration_sha256=8c74d305b1c352535b998374bf5198706302907ba5f4e530778f6b429f06626a. This is one trajectory for one model seed.

Per-episode counts below are differences of successive cumulative counters; final counters agree exactly with result counters. Total: 18792 advances/steps, 2400 location actions, zero ordinary evaluations and zero counterfactual branches.

## Actual chronological training curve

Returns are model milliseconds, with less negative meaning lower holding cost in that episode. Decimal conversion is shown alongside the exact fraction. Different conditions and different environment seeds occur along the sequence: upward/downward movement is not a causal learning effect. CPU is cumulative training-local partial CPU, not a whole-runner descendant receipt. Episode 1 CPU already includes BC and must not be treated as pure episode cost.

| ep | app | rho | environment seed | reward fraction | return ms | advances | actor/critic update delta | cumulative local CPU s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | MOBILENET | 0.2 | 3646198169202322 | -22949/40 | -573.725 | 518 | 20/20 | 53.251932 |
| 2 | MOBILENET | 0.6 | 667435395527044 | -5029/5 | -1005.800 | 442 | 16/16 | 83.052632 |
| 3 | MOBILENET | 0.9 | 688302196339416 | -198427/200 | -992.135 | 407 | 16/16 | 111.630539 |
| 4 | GRAY | 0.2 | 8220393443354504 | -2390311/200 | -11951.555 | 2616 | 84/84 | 315.491016 |
| 5 | GRAY | 0.6 | 8549647072156017 | -334136/25 | -13365.440 | 2768 | 88/88 | 530.924893 |
| 6 | GRAY | 0.9 | 7289342264968005 | -319551/25 | -12782.040 | 2707 | 88/88 | 740.099584 |
| 7 | MOBILENET | 0.2 | 2052271633609487 | -98473/200 | -492.365 | 521 | 20/20 | 769.449334 |
| 8 | MOBILENET | 0.6 | 2732830303832393 | -158423/200 | -792.115 | 399 | 16/16 | 795.853443 |
| 9 | MOBILENET | 0.9 | 2350291818346312 | -97327/100 | -973.270 | 427 | 16/16 | 825.433676 |
| 10 | GRAY | 0.2 | 7326091517202019 | -618981/50 | -12379.620 | 2663 | 84/84 | 1033.474563 |
| 11 | GRAY | 0.6 | 7897766818058392 | -2066243/200 | -10331.215 | 2471 | 80/80 | 1223.898689 |
| 12 | GRAY | 0.9 | 5642411992733763 | -555913/40 | -13897.825 | 2853 | 92/92 | 1445.112966 |

## Within-app/rho sequences

Each cell also changes environment seed. The differences are descriptive: a positive later-minus-earlier return means the later world had a lower observed cost, not that learning caused an improvement. There are only two observations per cell, without paired-world before/after evaluation, repeated evaluation or confidence intervals.

| cell | episodes | return ms sequence | later minus earlier ms |
|---|---|---|---:|
| MOBILENET/0.2 | 1 -> 7 | -573.725 -> -492.365 | +81.360 |
| MOBILENET/0.6 | 2 -> 8 | -1005.800 -> -792.115 | +213.685 |
| MOBILENET/0.9 | 3 -> 9 | -992.135 -> -973.270 | +18.865 |
| GRAY/0.2 | 4 -> 10 | -11951.555 -> -12379.620 | -428.065 |
| GRAY/0.6 | 5 -> 11 | -13365.440 -> -10331.215 | +3034.225 |
| GRAY/0.9 | 6 -> 12 | -12782.040 -> -13897.825 | -1115.785 |

All three MOBILENET cells have a higher later return. GRAY/.6 is higher; GRAY/.2 and GRAY/.9 are lower. This mixed pattern cannot establish learned improvement, failure, significance or generalization. Twelve episodes are 5% of the original 240-episode source design; neither number guarantees convergence. This report grants no continuation authorization.

## Available action statistics

N is macro_invocations/upload_heads, equal to public_advances in every episode. none counts uplink_job_id=None proposals. change includes start/switch/pause/resume by source definition; it is not a pure switch count or a direct measure of harmful preemption. pause/resume are proposal transition labels and do not measure actual restart/retransmission overhead.

| ep | N | none count / fraction | change count / fraction | pauses | resumes | forced heads, both kinds | upload choices >=3 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 518 | 28 / 5.405% | 489 / 94.402% | 13 | 12 | 11 | 496 |
| 2 | 442 | 18 / 4.072% | 415 / 93.891% | 10 | 6 | 7 | 427 |
| 3 | 407 | 16 / 3.931% | 375 / 92.138% | 4 | 3 | 13 | 389 |
| 4 | 2616 | 18 / 0.688% | 2582 / 98.700% | 12 | 10 | 6 | 2607 |
| 5 | 2768 | 13 / 0.470% | 2716 / 98.121% | 7 | 6 | 7 | 2753 |
| 6 | 2707 | 23 / 0.850% | 2658 / 98.190% | 16 | 14 | 7 | 2691 |
| 7 | 521 | 30 / 5.758% | 469 / 90.019% | 25 | 20 | 6 | 509 |
| 8 | 399 | 27 / 6.767% | 359 / 89.975% | 3 | 2 | 24 | 374 |
| 9 | 427 | 37 / 8.665% | 378 / 88.525% | 5 | 3 | 33 | 393 |
| 10 | 2663 | 21 / 0.789% | 2606 / 97.860% | 15 | 14 | 6 | 2649 |
| 11 | 2471 | 22 / 0.890% | 2410 / 97.531% | 16 | 15 | 6 | 2458 |
| 12 | 2853 | 20 / 0.701% | 2808 / 98.423% | 13 | 11 | 7 | 2839 |

Totals: none=273/18792=1.4527%; non-none=18519/18792=98.5473%; change=18265/18792=97.1956%; pause=139/18792=0.7397%; resume=116/18792=0.6173%. Pause/resume are subsets of change; these fractions are not mutually exclusive and must not be summed as an action distribution.

Location heads=2400, upload heads=18792; forced heads=133/21192=0.6276%, nonforced heads=21059. No destination-specific counts are recorded, so local/edge1/edge2/edge3 fractions cannot be recovered. Aggregate forced heads cannot be exactly separated into route/upload fractions from these files.

## Available update statistics and missing losses

BC actor updates=60, BC nonforced-head visits=32850. Visits include repeated optimization use, not unique labels. BC counts are constant from episode1 onward: assigning their first cumulative value to the episode1 difference does not mean BC ran again inside that episode. Update counts do not establish sufficient imitation or underfit. PPO actor and critic updates total620 each. Valid-transition ratios are observed repeatedly during four update epochs, so ratio observations are not independent environment samples.

| ep | clip count / ratio observations | clip fraction | mean joint KL estimator |
|---:|---:|---:|---:|
| 1 | 0/2032 | 0.00000% | 0.00048091 |
| 2 | 0/1748 | 0.00000% | 0.00013773 |
| 3 | 0/1580 | 0.00000% | 0.00003637 |
| 4 | 0/10444 | 0.00000% | 0.00003341 |
| 5 | 2/11048 | 0.01810% | 0.00004098 |
| 6 | 3/10804 | 0.02777% | 0.00005631 |
| 7 | 2/2064 | 0.09690% | 0.00024704 |
| 8 | 0/1512 | 0.00000% | 0.00002632 |
| 9 | 6/1580 | 0.37975% | 0.00061993 |
| 10 | 10/10632 | 0.09406% | 0.00027124 |
| 11 | 41/9864 | 0.41565% | 0.00044641 |
| 12 | 0/11388 | 0.00000% | 0.00032325 |

Total clip=64/74696=0.08568%; mean joint KL statistic=0.00020327. This is the sample average of ((ratio-1)-logratio), not an exact KL or strict trust-region bound. Low clipping says most observed ratios stayed within the threshold; it does not demonstrate adequate exploration, convergence or effective learning.

| Metric | Available in these raw files? | Limitation |
|---|---|---|
| Entropy, route/upload entropy | No | Source computes entropy but does not persist it here; action-change rate is not entropy. |
| BC CE, top-1 agreement, teacher probability | No | Counts cannot establish BC fit quality. |
| Policy loss, value loss, total loss | No | No loss time series; episode reward does not determine optimizer loss. |
| Value predictions, per-step return distribution, explained variance | No | No macro-step prediction/target tensors; only episode total returns. |
| Gradient norms and gradient-clip frequency | No | Ratio clip observations must not be interpreted as gradient clipping. |
| Destination proportions, pure switches, actual switching overhead | No | Only partial aggregate proposal counters exist. |
| Greedy BC/PPO actor-only performance | No | These are stochastic training episodes; ordinary evaluations=0. |
| Causal condition-specific learning effect or model-seed variance | No | Two distinct worlds/cell, one model seed. |

## Supported interpretation

Actual learning occurred and completed its declared12-episode prefix, including60 BC updates and620 actor/critic PPO updates. Recorded counts reconcile and no truncation is reported. Applications differ markedly in observed return scale, and each cell still has only two observations from different worlds. These records cannot separate policy learning from world variation, stochastic exploration, BC fit or long-horizon credit. They support neither universal RL failure nor a guarantee that more training will succeed. Early poor training remains evidence to preserve and diagnose; calling it early does not erase it.

This report does not approve any critic repair and proposes or authorizes no new training or physical evaluation.

## New partial CPU accounting

Root already accounted for the earlier rl_numeric_diagnosis as2.311440074 seconds partial CPU. That old amount is not charged again here. New local stdlib work: first parse/print process_time=0.057904 seconds (inner measured region0.008602 seconds; do not add these two). One attempted report-generation command failed at Python source decoding before parsing data or creating this report; its CPU was not measured and must not be silently zeroed. Shell/file-existence checks and tool/provider CPU remain incompletely metered. No remote commands, Torch or GPU were used in this follow-up. The generation time below is sampled before output writing/exit and remains partial administration.

Report-generation process: inner partial CPU=0.009151000s; cumulative process_time=0.055443000s. New observed Python cumulative subtotal=0.113347000s; partial only, excluding failed decode command, later write/exit and unmetered overhead. Do not add the old2.311440074s again.
