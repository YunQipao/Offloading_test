<!-- V7-FINITE-EVIDENCE-SUMMARY -->
# V7 已执行证据更新（最终独立审查已签结）

真实任务参考主机CPU测量已提供锚点；未获得安全委派的容器/cgroup控制能力，未做真实Linux quota/祖先竞争实验。官方只读机制和公开论文支持cap非服务保证；合成周期消费桶是E2抽象，不能称真实CFS服务轨迹。此限制未被伪装为已解决。

以下为保留的历史提案、协议及证据。

---

# V7 system evidence — independent first pass

2026-12-06; author: independent System Modeling Agent. Status: evidence and contract draft, NOT MODEL-READY. No simulation, training, container creation, cgroup write or CPU-load experiment was performed. No remote login by this agent.

## Sources actually inspected

- **PARTIAL_FULL_TEXT**, [Linux CFS bandwidth](https://docs.kernel.org/scheduler/sched-bwc.html), introductory mechanism, Statistics, Hierarchical considerations, Quota caveats (web lines 8–12, 56–106). A quota bounds consumption; runnable threads draw runtime through per-CPU slices. Ancestor exhaustion can throttle a child. Idle slices can retain runtime. Therefore quota/period is neither a minimum service promise nor a fixed wall-clock execution window. The current single-worker ideal reset bucket remains an abstraction; multi-core, slices, hierarchy and burst are not calibrated.
- **PARTIAL_FULL_TEXT**, [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), hierarchy and CPU interface (lines 20–23, 516–620). `cpu.max` exposes maximum and period; `cpu.stat` contains cumulative usage and throttle counters. Those are not a remaining-budget register. Installed-kernel interface semantics must be checked against its version; current docs distinguish own bandwidth throttling and ancestor-related local statistics. Never assume every listed counter exists on the server.
- **PARTIAL_FULL_TEXT**, [Kubernetes resource management](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/), requests/limits and CPU enforcement (lines 934–945). CPU limits are throttled, requests concern placement/resource allocation; neither is a deterministic per-period service calendar observable to an ordinary tenant. Container configuration must be read rather than inferred from application throughput.
- **PARTIAL_FULL_TEXT**, [OpenCV image filtering](https://docs.opencv.org/4.13.0/d4/d13/tutorial_py_filtering.html), convolution and averaging sections (lines 13–74). This supports a CPU image-processing workload family, but supplies no CPU-time calibration for our devices.
- **PARTIAL_FULL_TEXT**, [OpenCV object detection](https://docs.opencv.org/4.13.0/d5/d54/group__objdetect.html), index lines 10–25. Supports concrete detection APIs; does not establish CPU time, edge deployment or compact output byte count for a particular model.

These pages were browsed directly, not inferred from search snippets. No performance values from them were claimed as measurements.

## Actual read-only platform observations

Local `uname -s` returned `Darwin`. Docker CLI exists at `/Users/palma/.docker/bin/docker`; `docker context show` returned `desktop-linux`; `docker info --format '{{.OSType}} {{.CgroupVersion}}'` failed because `/Users/palma/.docker/run/docker.sock` did not exist. No daemon was started and no container/image was created or downloaded. This rules out a presently available local Docker Linux measurement session, not all possible authorized server isolation.

Safety test for a later Director-approved Linux probe: read own process cgroup membership, kernel version, controller/mount mode and delegation metadata. Run only in an already safely delegated project subtree or project-only container under the authorized project; no writes to shared/root/ancestor cgroups and no privileged containers. If creating a cgroup requires writing outside the authorized project scope, do not perform it under existing directory-only authorization. Resource caps, PID ownership and cleanup must be project specific. Snapshot the effective ancestor caps read-only where legitimately visible, never modify them. Lack of safe delegation permits the user's documented-evidence fallback.

## What calibration would and would not establish

A separately registered, resource-limited CPU task could compare baseline/limited execution across release offsets and continuous/bursty arrivals. Each quota/period/seed/repeat/competition case is a separate ordinary unit; failures count. Record process CPU, wall completion, usage/throttle-counter deltas and configuration. Competing load only within our own limited group, never other tenants. Parent-cap cases require an owned parent hierarchy. These are plans, not executed results.

Observed wall duration is not a transferable instruction-count label. A single host does not establish mobile/edge speed ratios. Even a successful single-core probe does not validate multi-core CFS or arbitrary scheduler competition. The smallest defensible V7 model remains explicitly synthetic with platform-inspired caps until calibrated.
