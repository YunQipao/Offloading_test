# V7 actual training curves

First C3 replica completed all240 episodes across240 distinct training worlds (40 per application/load cell). Exact raw-derived curves: results/v7/processed/d_training240.json; report research/v7/d_training240_analysis.md; figures/v7/d_training240.png and.svg. No smoothing, independent-repeat CI, convergence or cross-world stationary-learning claim is inferred. Cost units are modelms; CPUcost is measured separately.

Stochastic training improves strongly. Already-paid fixed greedy validation at100 and200 is unchanged: MN/.6 95.515ms, MN/.9 94.930ms, Gray/.9 21.080ms, all-local behavior. Final240 all three fixed results remain95.515/94.930/21.080ms, equal ownBC and ALL_LOCAL; matureAVG/M1 MN/.6 is89.270. Final ACTUAL MN/.6/.9 PPO is110.255/107.090ms versus ALL_LOCAL100.905/100.335, still all-local. These final rows are now complete; they do not isolate a learned decision-quality benefit. These are known development worlds, not confirmation.

One actual modelseed only. C3 has234001registered trainingadvances,48000locationproposals,Actor7815/Critic7816,BC60updates. Teacher unique route2400+nonforcedupload885=3285labels; tenepochs create32850EXPOSURES, not unique examples. BC averages head groups separately, so exposure counts do not prove head weighting imbalance.

B actual MLP trained100epochs/600updates on TRAIN-only fitting parents; SIGNAL selectedepoch1. Laterloss reduction did not improve SIGNALregret. Exact coverage and allcurves retained in results/v7/raw/V7_B_FULL20_MLP_SEED31001/target/fit. Offline SIGNAL and stochastic training are not independent closed-loop evidence. No extra seed/hyperconfiguration was launched after these outcomes.
