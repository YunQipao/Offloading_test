# Independent value admission — Route D single critic-unit revision

**Decision: CONDITIONALLY ADMIT the proposed critic-only fixed-SI conditioning as D's sole scientific revision1/1, and support a bounded actual-training pathway under new exact C3/C4 configurations after source/correctness/resource gates. Do not automatically continue the poorly conditioned C1checkpoint to240episodes.** This is a standard baseline repair, not an originalRLcontribution or evidence of positive method value. No new model/training run, source change, reserve release, confirmation or scale approval is made by this report.

## Independent raw-first scope

I first read `V7_D_C1_PREFIX12_SEED1` receipt/result, all12episode start/complete progress records and teacher_transform lineage. I then inspected checkpoint metadata/stored float arrays numerically with Python standard-library zip/pickle-metadata/struct parsing: an allowlist mapped tensor rebuilds to inert descriptors and storage bytes; no Torch import/deserialization into a model, model construction, forward, gradient, fit or environment execution occurred. Only afterward did I read `rl_numeric_diagnosis.md`, relevant frozen model/training source and primaryRLpapers. No sealed/reserved payload or new model's outcomes were accessed. Only this assigned report is written; old raw, source, reviews and checkpoints remain unchanged.

The checkpoint's SHA256 independently matches `3739218f38bc98bb98d8db90916588ad5d24c03d8937e3aec796fdded3ee27fb`; metadata says prefix_complete,12episodes, seed7308001, replica0and config8c74d305…. Model/training/Dentry source bytes match the real receipt's input identities. Receipt source aggregate is `e0915e29d9438c1660d17146d720c34ae735060ef167f1d311b84d618cfd77a8`. New revision source is still being implemented in work/; this report approves its mathematical contract only, not an uninspected executable version.

The numeric byte/metadata parse measured1,833,000ns(.001833s)processCPUafter standard-library imports through printing the bound/counters. It excludes raw/source reads, report creation, later checks, startup/tool/providerCPU. This is partial administration measurement, not target cost or a claim that untimed work was zero.

## What the actual12episode run establishes

Receipt SUCCEEDED/exit0, no timeout, result/accounting error or incompleteadvance. It reports1458.762458targetCPU seconds,1500.493026wall seconds,621404160bytepeakRSSand.938025407runnerCPU seconds. Result/progress agree on12completed full-drain training episodes,18792attempted/completed advances,187857physical ticks,2400location heads,0ordinaryevaluation/0CFfor this training start. The completed12x200locations and stop/PREFIX_COMPLETEare real training evidence, not the earlier synthetic derivative audit. Teachertransform has all12paid fitting parents/1407macro rows with schema/lineage metadata;8signalparents remain excluded.

Actual optimizer work is BC60actor updates/32850nonforced-head visits; PPO620actor and620critic updates;18674actor-valid macrotransitions and21059nonforced heads. The model was trained. This establishes neither effective learning nor sufficient imitation: noCE/top1/teacher-probability evidence was logged to diagnoseBCfit, and counter totals alone cannot prove underfit. Lowclip64/74696and small aggregate ratioKLdo not certify learning sufficiency. Proposed upload changes18265/18792include starts/pauses/resumes/switches; they are not a validated count of harmful physical preemptions.

| Episode pair | Application/rho | Recorded all-job training J ms |
|---|---|---:|
| 1 / 7 | MobileNet .2 | 573.725 / 492.365 |
| 2 / 8 | MobileNet .6 | 1005.800 / 792.115 |
| 3 / 9 | MobileNet .9 | 992.135 / 973.270 |
| 4 / 10 | Gray .2 | 11951.555 / 12379.620 |
| 5 / 11 | Gray .6 | 13365.440 / 10331.215 |
| 6 / 12 | Gray .9 | 12782.040 / 13897.825 |

These are stochastic training returns on different worlds under exploration, not paired greedy-policy comparisons against the mature teacher/selector. Twelveepisodes are5%of the declared240; their lack of consistently good returns cannot establish PPO/RLinvalidity or convergence failure. They do reveal expensive exploratory trajectories: average1566publicadvances/episode and121.5635targetCPU seconds/episode. Naively extending this observed total-per-episode rate to240gives8.1042CPUhours for one replica, including amortized initial transform/BCcost; this is a crude projection rather than a cost promise. It argues against automatically spending hours on an identified numeric mismatch, not for a new budget.

## Independently verified critic mismatch

Frozen critic is Linear128→32,Tanh,Linear32→1on detached public actorcontext. The final output is unbounded over trainable parameter choices; no hard architecture limit forces values below10ms. At the actual checkpoint, however, each tanhhiddencoordinate has absolute value≤1and the stored last-head bytes give

`|V(context)| ≤ |b| + sum|w_i| = .09629926085472107 + 9.486850634217262 = 9.583149895071983ms`.

I independently reproduced that bound without a forwardpass. Gray first-record MonteCarlotarget magnitudes10331–13898msare roughly1078–1450times it. With complete undiscounted return aggregation, these are genuine critic training targets. For target-13897.825, any output under this final checkpoint has residual magnitude at least13888.242ms. This is a current value-range/target-scale mismatch, not a measured distribution of actual minibatchMSEor proof of its sole causal contribution to bad behavior. Earlier checkpoint weights/values were not logged, so a precise historical critic-fit curve cannot be reconstructed.

The critic detaches actorcontext and uses a separate optimizer/backward/gradientclip. Therefore its large raw-msMSEdoes not directly dominate actorgradients. Adam and separate norm clipping also break a simplistic assertion that multiplying targets scales every update proportionally. Potential issues include finite-budget value fitting/variance control, actorcontext drift, exploration and long-horizon jointcredit; this evidence isolates no universal cause. Do not addBCepochs, entropychanges, rewardbonuses or newcreditmechanisms based on speculative diagnosis.

Primary evidence supports treating value conditioning as mature practice: [PPO](https://arxiv.org/pdf/1707.06347), PARTIAL_FULL_TEXT pp2–5, clipped surrogate, squared value loss and finite sample/update cycle; [vanHasselt etal., Learning values across many orders of magnitude](https://proceedings.neurips.cc/paper/2016/file/5227b6aaf294f5f027273aebf16015f2-Paper.pdf), PARTIAL_FULL_TEXT pp1–3, targetscale dependence, normalized values/inverse output transformation and distinction from changing rewards. Neither gives success/convergence guarantees here. The proposed fixedSIconversion is not adaptivePopArt and inherits none of its empirical results as an offloading result.

## One precise Drev1 contract

The proposed change is scientifically coherent and sufficiently narrow:

1. Fix `S=1000ms/second` from SIunits before results. No empirical scale optimization, adaptive normalization, scalegrid, rewardclip or per-application weighting.
2. Environment Fraction holding rewards, returns and reportedJstay inms. Actorfeatures/architecture/actions, causal masks/virtual commitments,BCdata/order/epochs/batches, sampling/seeds, gamma/lambda, actoradvantage normalization, PPOepochs/batches/lr/clip/entropy/valuecoefficient/gradientclip and physical law stay frozen.
3. Let the critic's internal scalar beu_secondsand return `V_ms=S*u` wherever the collector/old_value/actoradvantage requires physical value. Store old_valueinms and retain exactly `(G_ms-old_value_ms-mean_ms)/std_ms`foractorupdates.
4. Fit critic only using unchanged coefficient times `mean((u-G_ms/S)^2)`, equivalently physical-msMSE/S². Retain its separateAdam/clipsettings. Do not accidentally divide the environment reward or actoradvantage twice, use seconds asold_valueagainstmsreturn, or merely scale the forward output without scaling the loss.
5. At fresh matched initialization divide only the lastcriticweight andbiasbyS, then exposeoutput×S. This preserves initial physicalV in real arithmetic and uses no additional randomness. Freshcriticoptimizerhas no old moments. Floatingpoint equivalence needs an appropriately explicit numerical check; exact bitwise equality need not hold after multiplication/division. This is deliberate optimization reparameterization/conditioning, not numerically identical training.
6. NewC3/C4config/checkpoint identities include unit/S/init/lossmetadata and reject oldcross-unitresume. Startfresh; do not reinterpret the old C1critic/checkpoint, optimizer moments or audit artifact. Actor-only exports have nocriticdependency; metadata must not introduce runtime actorfeatures or newactionrights.

This uses the singleDscientificrevision1/1once admitted/frozen; C3/C4are the BC-initialized/scratch versions of the same repair, not two new mechanism searches. OldC1prefix, BC-onlyactor, trainedactor, failures and negative trainingreturnsmustremain. Newconfiguration/start/CPU/stepchargesare real and cannot be hidden as mere “unitlabels.” Any model audit still counts under the existing contract. Mature normalization is an admissible standard-baseline repair; it cannot alone be advertised as algorithmic originality.

## Bounded actual-training pathway and necessary gates

**Support actual training under the revised contract after exact source review**, rather than more metadata-only claims or automatic8hourC1continuation. First engineer/reviewerchecks must verify initial physicalVpreservation, unitconsistency at collector/oldvalue/loss/actoradvantage boundaries, separatecriticgradientisolation, actor-onlyload, strictunitresume rejection, unchanged fitting/signaldata and sampler/configlineage. They must use the actual final worksource/hash, not this mathematical endorsement. Auditoutputs remain non-research artifacts.

The first real revised C3start should retain a predeclared clean early resource/diagnostic checkpoint, followed by a finite schedule within reconciled existing budgets. The checkpoint/observer is an execution protocol, not another reward/algorithmicmechanism. Log enough to resolve the actual mismatch: value/target ranges in bothdeclaredunits, criticMSE or explainedvariancewithcorrectscale, gradient/clip diagnostics, actor/nonforcedupdates and allrequiredreturns/cost byapp/load. Observerstatistics may not pick newS/lr/entropy/architecture or selectfavorableepisodes. Failure/unknownaccountingstopsandretainscharges.

I do not require another unlimited collection or a separate hidden converterrun. Reuse exact12fittingteacherdata with honest meteredtransform; preserve8signalexclusions. No formal efficacy claim before frozen greedyactor-only comparisons against BC-only, matchedscratch and the strongdevderivedapp/rhoselector/AVG/cheapALL_LOCAL undertheproperclock. C3versusC4retains the imitationinitializationquestion; the criticrepairshouldnotbeconfoundedwithchangedBC/actorparameters. Whether allthreeC3replicas plusC4fit the sharedremainingbudget needs actualcostdataandindependentreconciliation, not multiplication of an optimistic newlearningcurve.

A revised 12-episode checkpoint can establish real updates, cost, and whether value fitting begins to address the documented scale mismatch. It cannot prove convergence or positive J. A longer run may then be considered only through the original finite gates. If the revision fails, retain INCONCLUSIVE/NO-GO(scope) as warranted; no Drev2, adaptive PopArt, altered reward, BC rescue or hyperparameter sweep follows automatically. Existing A stop, C public-information diagnostic and B cost-protocol bounds are separate and unchanged.

## Final admission

**One Drev1: CONDITIONAL ADMIT/GO-RESEARCH for critic-only fixed SI conditioning and its bounded actual training validation, pending independent exact source/readiness/resource gates.** Continuing the current poorly conditioned C1 is not recommended as the default next step. The evidence supports an honest numeric diagnosis and a falsifiable repair test; it does not prove BC underfit, architectural incapacity, RL failure or a positive effect from the proposal. All global CPU/ordinary/CF/step/config/start limits and the authoritative confirmation reserves remain unchanged.
