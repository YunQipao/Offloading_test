<!-- V7-FINITE-EVIDENCE-SUMMARY -->
# V7 已执行证据更新（最终独立审查已签结）

实际采用文献驱动合成20×10/3边缘，名义rho .2/.6/.9与MobileNet/Gray参考主机任务。测得有限到达下本地队列仍偏轻，名义负载不等于持续竞争；未事后制造突发/削弱本地来帮助候选。参考主机CPU不代表真实手机或无线部署，全部泛化受此限制。

以下为保留的历史提案、协议及证据。

---

# V7 workload calibration — first-pass draft

No calibrated workload has been frozen or benchmarked. Values below are arithmetic diagnostics and prospective design, not deployment data or simulator results.

## Audit of inherited V6 scale

Source inspected: `simulator/v5_workload.py:main_public_law`, `simulator/v6_workload.py:build_main`, `research/v6/model_contract.md`, V6_REPORT. Mean reference work is 50ms from the 20/50/80ms marks and 1/4,1/2,1/4 probabilities; independent multiplier expectation is one. Local speed 0.3 gives nominal mean local service 166.667ms. Twenty devices each have their own worker: they are not contending for one shared local CPU.

V6 has two jobs/device over a nominal five-second arrival interval. The rough long-run offered-load proxy per device is `(2/5)*0.166667 = 0.0667`. Its initial event burst differs from stationary arrivals; this arithmetic is not its measured utilization, delay or exact finite-window load. Nevertheless it explains why increasing only device count cannot repair per-device underload.

Mean input is 281250 bytes. At the stable 3400/5100 bytes/ms rates, serialization alone would be 82.72/55.15ms without airtime contention. Edge speed times mean cap fraction is 0.16/0.30/0.48 reference-work units/ms, so nominal mean CPU service is 312.5/166.667/104.167ms. Only edge3 clearly improves nominal CPU service over local; its nominal saving 62.5ms can be largely consumed by upload before control/return/queueing. These are idealized mean-rate calculations, not estimates of periodic first-passage completion times. They motivate representative calibration rather than making local slower by fiat.

## Application contract and missing parameters

Use one first application family: CPU image preprocessing or image detection, supported by the official OpenCV interfaces linked in SYSTEM_EVIDENCE. Freeze one concrete operation and output contract before any load tests. For an explicitly synthetic RGB uint8 640×480 image, uncompressed input is `640*480*3=921600` bytes (derived, not measured camera traffic). A same-size filtered-image output is also 921600 bytes; do not silently replace it with a tiny result. Detection output can be compact but depends on detector, actual detection count and serialization; it needs a separately documented contract. Do not mix full-image filter compute with detector result bytes.

CPU cost, JPEG compression, device/edge speed ratios and actual arrival rates remain OPEN. Literature-driven values may be adopted only with exact source/model and access level. No number in V6 becomes a validated application measurement by reuse. Network Markov traces are synthetic, not measured 5G. An optional second family should be added only if it changes a meaningful compute/byte ratio and has an equally complete contract.

## Minimal prospective workload ladder

1. Exact cases: 3–6 tasks, 2 edges, deterministic known-law case followed by one finite-support partially observed case. Use explicit bytes/work and causal release times. These are correctness/headroom anchors, not workload calibration.
2. First moderate cost probe: 20 users ×10 tasks, 3 edges. Only after measuring CPU/memory should 20–50 users ×10–30 tasks be frozen. No 100-user scaling yet.
3. Per-device arrival rates derive from service, not arbitrary task count. Let measured or disclosed synthetic local CPU demand be `S_L`; choose `lambda=rho/E[S_L]` for rho in 0.2,0.6,0.9. With inherited nominal E[S_L]=0.166667s ONLY as an illustrative synthetic fallback, rates are 1.2/3.6/5.4 jobs/s/device. These are offered local loads before routing; realized local/edge load changes under policy. Keep first arrivals, warmup, finite horizon and complete drain rules explicit.
4. Keep identical marks/service/bytes across load cells; vary arrival rate prospectively. Keep all-local legal. Change compute/byte ratio only as a separately sourced task class, not a post-hoc favorable setting. Baseline failure at heavy load is not by itself evidence of innovation.
5. Edge aggregate capacity need not scale with users, but resulting saturation must be reported. A fixed three-edge system can naturally have a radio/edge bottleneck as demand increases; do not erase queue overflow, missing completions or overload by reporting only finished jobs.

Before freeze: choose operation/output and parameter provenance, document controllable versus latent quantities, prospectively define light/mid/heavy and compute/byte cells, then register a complete comparison matrix with all baselines. No application load or simulator-cost measurement was executed by this agent.


## Actual reference-host CPU application measurements (V7, not controller training)
Gray contiguous batch:1000calls,1.181673758processCPU s and1.182743rusageCPU s, mean1.181674ms/call; input921600B/output307200B. One batch is one host replicate, not1000independent samples. Short per-call CPU zero readings in the old/raw protocol remain a CONTROLLED_LIMITATION; specific root cause has not been demonstrated despite raw self-description calling them resolution artifacts.
MobileNetV2 full decode/transform/forward/softmax/serialize batch means (single CPU thread): smooth18.885787ms at13439JPEG bytes; mixed20.296813ms at123121bytes; noise21.448670ms, output4000bytes each. These are synthetic images and one Linux reference host, not measured smartphone performance, natural-photo distribution, or cgroup quota service. No S/L parameters were changed by these measurements. External pretrained weights are task workload assets, not trained offloading policies.


## Actual contention audit: frozen workload validity boundary
Independent readonly36rawrecord analysis research/v7/contention_scope_audit.md (all12ALL_LOCAL and24matchedM0AVG/SEPARATE) shows regular per-device arrivals (IAT CV approximately.037–.043) and narrow MobileNet service marks (CV approximately.053–.054). Local workers are continuous0.25peak, not quota-capped. MobileNet ALL_LOCAL enqueue-to-dequeue wait is exactly0 in both low/mid worlds, only.605/.545modelms atnominalrho.9 (max8ms). Thus nominalrho calibration repairs the V6 lowduty issue, but does not establish bursty/local-backlog stress. Shared uploads and edge queues/cap stalls are actual inMobileNet; Gray strong controls remain alllocal. No post-outcome parameters changed; claims limited to these regular synthetic arrivals, not real traces/heavy-tailed/stationary saturation.
