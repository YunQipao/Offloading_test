# D persisted training behavior: fixed-cohort read-only analysis

## Cohort fixed before outcome inspection
Selection was frozen from progress/manifest structure before reading latest decision values: highest complete episode N=57 in V7_D_C3_TO100_SEED1; floor(N/6)×6=54, hence latest cohort49–54. Every selected gzip already had a closed complete manifest entry. No fallback was needed. The comparison cohort is the prescribed first complete cycle1–6 from V7_D_C3_PREFIX12_SEED1. Subsequent progress was not substituted and no best epoch or best cell was selected. Each cohort contains exactly one episode per application/rho; worlds differ across cohorts. The selection is descriptive and cannot identify a causal time trend.

## Main finding
The stochastic policy remains broadly spread over legal choices. All2400 route heads have four legal destinations and no forced route: meanP(local) is0.296–0.347 in the first cycle and0.345–0.416 in the latest cycle. It is far from a deterministic local preference. Upload conditional entropy remains almost maximal after accounting for the number of legal candidates. These observed choices can expose expensive offloading and diffuse allocation among many pending uploads; they do not demonstrate greedy deployment behavior or actual payload transfers. Weak stochastic training returns are not explained by every macro being forced or by persistent None upload proposals.

The critic is poorly calibrated to these sampled physical MC returns, with large signed errors that vary by application and cycle position. The checked persisted probabilities, action identity order, entropy, reward/return identities and physical value-unit arithmetic are internally consistent. This analysis identifies no concrete new coding defect. Broad support, limited imitation dose, joint credit and changing heterogeneous finite states are plausible ordinary learning difficulties, not a proof of one unique cause. No revision, rescue, new experiment, readiness/efficacy decision or training cancellation follows. Frozen D240 continues.

## Source and schema checks
Read only scripts/v7_route_d_entry.py:RolloutObserver (the supplied methods/... entry path does not exist), methods/v7_route_d_training.py and methods/v7_route_d_model.py. The observer logs after complete MC computation and before the episode PPO update. For all12 episodes the closing record and manifest counts agree, compressed hashes match, and the closing evidence says RNG and actor/critic state were unchanged by logging. All rows use source538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081 and logical config346d46f39c03f7e16aa68f9d763e4bfb41cce8c837cfa4c9cba1c57ea4ae19dc. Current three source-file hashes match between local/server and are recorded in JSON. No project module was imported by this analysis.

Route choice_ids are exactly[0,1,2,3], in destination order, and selected index/job_id/destination matches each original assignment. Each upload choice_ids list matches the persisted original candidate IDs and selected_job_id/proposed uplink_job_id. Legal selected choices, zero masked probability, probability sums, per-head chosen probabilities and entropy recomputed from probabilities were checked. Forced means exactly one legal candidate; policy-gradient eligibility means more than one. Conditional log probabilities and nonforced entropy sum to stored joint quantities. Raw advantage equals MC−old_value; normalized advantage matches the recorded per-episode mean/scale and has finite mean approximately0 and SD1 over eligible macros. These are arithmetic/schema checks of existing logs, not new actor/critic forwards.

All route counts below are chosen **proposals**, including heads of any later uncommitted or validation-adjusted macro. They are not routed physical completions, effective actor actions, payload counts or upload-byte measurements. The JSON retains uncommitted/changed-on-validation macro counts; zero or one terminal macro per episode was uncommitted (five across the12 episodes), and0–6 committed macro actions differ from their proposed actions. No physical-route or payload claim is inferred from those proposal counts.

## Route heads and actual stochastic probabilities
Each row has200 proposed route heads. H is conditional entropy in nats over nonforced heads; H/logK uses the actual legal count K and approaches1 at uniform support. Here K=4 for every route head, forced route count0, nonforced route count200. MeanP(local) reads the probability at verified destination0, rather than assuming an arbitrary vector index.

|Cohort|Ep|App|rho|Proposals local/e1/e2/e3|MeanP(local)|Route H|Route H/log4|Training J ms|
|---|---:|---|---:|---|---:|---:|---:|---:|
|first|1|MOBILENET|0.2|68/42/42/48 |0.2961|1.3807|0.9960|596.475|
|first|2|MOBILENET|0.6|56/48/46/50 |0.3019|1.3793|0.9950|1742.780|
|first|3|MOBILENET|0.9|56/50/57/37 |0.3109|1.3767|0.9931|1666.175|
|first|4|GRAY|0.2|70/42/44/44 |0.3384|1.3667|0.9858|16176.680|
|first|5|GRAY|0.6|69/34/43/54 |0.3459|1.3633|0.9834|16720.700|
|first|6|GRAY|0.9|73/44/42/41 |0.3468|1.3628|0.9831|16278.295|
|latest|49|MOBILENET|0.2|81/44/42/33 |0.4156|1.3199|0.9521|362.400|
|latest|50|MOBILENET|0.6|84/42/37/37 |0.4156|1.3198|0.9520|1350.025|
|latest|51|MOBILENET|0.9|72/35/52/41 |0.3919|1.3365|0.9641|1724.785|
|latest|52|GRAY|0.2|68/53/45/34 |0.3453|1.3634|0.9835|16822.240|
|latest|53|GRAY|0.6|62/52/39/47 |0.3467|1.3628|0.9830|18591.985|
|latest|54|GRAY|0.9|79/40/35/46 |0.3695|1.3509|0.9745|14249.405|

The first cycle is already after the existing BC phase: all12 episode-complete counters retain bc_actor_updates=60 and bc_nonforced_heads=32850. Configuration specifies10BC epochs;60 is actual optimizer updates, not60epochs or a fresh training task. The raw actor probabilities demonstrate only a modest imitation preference. The training policy samples from softmax (greedy=False); later actor-only deployment uses greedy=True. A distribution with local as its largest probability can still sample mostly remote choices when local probability is around0.3–0.4. These logs do not measure what the frozen greedy policy would achieve.

## Upload masks, entropy and effective choices
Upload probabilities cover None and currently eligible jobs. K is the count of legal mask entries, not the number of positive payloads. Every upload mask entry in these sampled rows is legal; K varies with observed candidate availability. Entropy here averages nonforced upload heads only. Forced heads have entropy0 and no H/logK is defined for K=1. No-effective-choice macro means valid_policy_heads=0; a forced upload head can coexist with nonforced route heads, so its count can exceed no-choice macros.

|Cohort|Ep|Macros|Upload forced/nonforced|MaxK|Upload H|Upload H/logK|None proposal %|None % nonforced|No-choice macros (%)|
|---|---:|---:|---|---:|---:|---:|---:|---:|---|
|first|1|491|6/485|39|2.9832|0.99255|4.073|2.887|5 (1.018)|
|first|2|546|4/542|116|3.8903|0.99381|2.015|1.292|3 (0.549)|
|first|3|507|4/503|120|3.9153|0.99396|1.972|1.193|3 (0.592)|
|first|4|2994|6/2988|131|4.5956|0.99817|0.534|0.335|5 (0.167)|
|first|5|3084|6/3078|132|4.5959|0.99777|0.649|0.455|5 (0.162)|
|first|6|3054|6/3048|128|4.5723|0.99636|0.458|0.262|5 (0.164)|
|latest|49|505|24/481|24|2.5106|0.99508|10.099|5.613|22 (4.356)|
|latest|50|523|8/515|92|3.7138|0.99572|4.780|3.301|7 (1.338)|
|latest|51|544|32/512|112|3.9828|0.99913|7.904|2.148|31 (5.699)|
|latest|52|3154|6/3148|133|4.5642|0.99992|1.617|1.429|5 (0.159)|
|latest|53|3258|8/3250|139|4.6388|0.99998|1.688|1.446|7 (0.215)|
|latest|54|2849|6/2843|122|4.5028|0.99998|2.141|1.935|5 (0.176)|

Raw upload entropy can rise simply because more jobs are eligible: first-cycle MobileNet at rho.2 has H2.983 with maxK39, while Gray at rho.6 has H4.596 with maxK132. Normalized values show both are close to uniform, rather than one being automatically more exploratory because its raw H is larger. Latest Gray upload H/logK is0.99992–0.99998. Latest no-choice macros range0.159–5.699%; most macros still contain at least one nonforced head. None is sampled in0.458–4.073% of first-cycle macros and1.617–10.099% of latest macros; the separate nonforced percentages avoid counting unavoidable None-only heads as learned idling.

Near-uniform upload proposals among many pending jobs can repeatedly choose different jobs; pause/resume progress is preserved by the frozen physical contract. This is a plausible way diffuse sampling spreads service. The logs analyzed here do not contain enough physical upload/service detail to quantify actual preemption, transferred bytes, network waiting or a causal delay contribution, so proposal entropy is not relabeled as measured airtime contention.

## MC returns versus physical old critic values
The exact whole episode reward is negative mean all-required-job flow, so trainingJ=−whole_reward. Per-macro MC is remaining negative holding return, not the full episodeJ at every decision. The critic network scalar coordinate is seconds, but PublicCritic.forward multiplies by1000 and retained old_value is physical ms; it must not be divided by1000 again for comparison with MC. The source uses squared value loss divided by1000² and actor advantages in physical ms before normalization. Values below average decisions within one finite episode, without independent-macro statistical inference. Bias is old_value−MC: positive is overly optimistic, negative is overly pessimistic.

|Cohort|Ep|App/rho|Mean MC ms|Mean oldV ms|Bias ms|MAE ms|RMSE ms|
|---|---:|---|---:|---:|---:|---:|---:|
|first|1|MOBILENET/0.2|-320.886|-0.243|320.643|320.645|377.850|
|first|2|MOBILENET/0.6|-741.963|-55.401|686.563|697.781|914.716|
|first|3|MOBILENET/0.9|-669.978|-203.318|466.661|554.538|739.229|
|first|4|GRAY/0.2|-6972.190|-388.227|6583.963|6629.532|8295.546|
|first|5|GRAY/0.6|-7141.632|-1467.851|5673.781|6033.132|7704.307|
|first|6|GRAY/0.9|-7027.798|-2519.679|4508.119|5355.119|6777.810|
|latest|49|MOBILENET/0.2|-193.400|-7965.437|-7772.037|7772.037|7987.664|
|latest|50|MOBILENET/0.6|-587.242|-6813.943|-6226.701|6226.796|6921.785|
|latest|51|MOBILENET/0.9|-692.290|-1459.639|-767.349|2473.628|3331.376|
|latest|52|GRAY/0.2|-7082.278|1281.447|8363.725|8363.725|9258.085|
|latest|53|GRAY/0.6|-7923.336|-6171.280|1752.057|2478.845|3084.395|
|latest|54|GRAY/0.9|-6052.602|-7074.271|-1021.669|1203.966|1542.369|

First-cycle critics begin near0 for MobileNet and become increasingly negative as updates follow each complete rollout. The three long Gray episodes then contribute many more minibatches: episode-complete cumulative PPO/critic updates go52→148→248→344 at episodes3–6, compared with16→36→52 for episodes1–3. Latest counts are2668,2688,2708,2808,2912,3004 after episodes49–54. These counters include the episode update **after** the logged pre-update value snapshot. Episode lengths therefore give heterogeneous cells different numbers of macro/minibatch contributions even though enrollment rotates one episode per cell.

Latest MobileNet mean oldV is−7965/−6814/−1460ms while mean MC is−193/−587/−692ms. Latest Gray at episode52 has mean oldV+1281ms despite nonpositive MC, then episodes53–54 have signed biases+1752/−1022ms. A positive prediction is possible because the scalar value head is unconstrained; it is not evidence of an inverted physical reward sign. This supports poor/shared critic calibration across these heterogeneous sampled states. Per-episode advantage normalization cancels a common constant offset but does not repair state-dependent value shape errors or establish useful credit to a particular route/upload head.

The actor uses the sum of nonforced conditional log probabilities for its joint action and a common macro advantage. A macro can contain several route heads plus an upload head, while MC includes future required-job holding costs; route-specific causal marginal costs are not observed here. Near-uniform actor support, such shared credit, limited BC and large changing critic errors are compatible with difficult learning under this frozen contract. The observed identities do not distinguish which dominates. No evidence here establishes a new source bug, a reward/unit failure or a justified extra revision.

## Scope and measured analysis cost
These are actual paid stochastic training rollouts, not greedy evaluation, confirmation, held-out performance, matched-world comparisons or a population learning curve. Latest vs first uses different world seeds and different earlier update histories; no percentage improvement, efficacy or convergence claim is warranted. No checkpoint, teacher tensor, reserved/sealed input, future virtual input or partially written episode was read.

The selected local stdlib streaming pass used 0.459226processCPU seconds, 0.459393wall seconds and 17.77MiB peakRSS (macOS native RSS bytes). The selected server pass used 1.210487processCPU seconds, 2.494230wall seconds and 26.98MiB peakRSS (Linux native RSS KiB), with1GiB address-space limit and this analysis process pinned to one already allowed CPU. No other process affinity changed. Local stdlib parsing used little measured RSS but macOS affinity/address-space enforcement was not available safely. Preliminary inspection, a failed resource-limited wrapper, a syntax-only failed attempt, a redundant successful local pass, SSH, report generation and tool/provider/model CPU are not fully metered; the selected-pass figures are explicitly partial, never total auditCPU.

Only research/v7/d_training_behavior_analysis.md and results/v7/processed/d_training_behavior_analysis.json were written. No new physical episode, NN forward, optimizer step, fit, eval or persistent analysis job was launched; no source/raw/budget/ledger/state/checkpoint/process mutation was made. The report supplies descriptive mechanism evidence while frozen D240 proceeds.
