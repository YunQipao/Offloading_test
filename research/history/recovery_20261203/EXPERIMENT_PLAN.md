# Finite correctness execution freeze — C01

Before execution: independent A permits only fixed deterministic conservation/reference validation. Model pre-registration preserved verbatim in research/model_and_prereg.md. Engineer original commits c7a4a04,7885c64,fdbe576 are integrated as121ab39,1643d2a,13cbfd5; raw code hash is authoritative.

C01 combines the executable R01/R02/R05 portions into one process: fixed deterministic_v1 suite,11 check entries,17 event evaluations +7 integer CPU-reference evaluations. No random seeds or search. All24 subevaluations are conservatively charged as24 experiment-run units, despite a single OS launch. Each receives parentID/E### and an immutable JSON-pointer/input hash in the registry. CPU/RSS are counted once at parent process, not multiplied across24 calls. Failed suite still charged24 reserved units; individual traces/check failures retained. Ordinary exception does not erase earlier subcases.

No128 grid (R03/R04), full byte-label/storage proof, two-worker simultaneous release, official algorithm reproduction, mobile prototype, scale or performance comparison is approved. Their status is UNRUN. The independent CPU reference is algorithmically separate but written by the same Engineer; external Model/Reviewer manual checks add independent reasoning, not an independent author implementation claim.

Primary acceptance: each declared fixed check exact equality, CPU nonoverlap and transmitted-capacity assertions, inspected causal event traces, no unexplained mismatch. Integer/rational fixtures use zero tolerance. Correctness pass does not approve novel hypothesis or establish real problem magnitude. Revisit scientific mechanism only with new evidence. L4 main-innovation NO-GO if outcome only reproduces known cancellation semantics.

Limits: one CPU,128MiB AS,10CPU s,20wall s, no GPU/subprocess/external data; fresh resource preflight and flock. Exact approved config hash required by runner. Future reproducibility run would need separate replica identity and preregistered budget; no automatic repeat.
