# B candidate target single-process safety premise — review B

Decision: CONDITIONALLY SUPPORTED for the exact MF550b **candidate_eval / ROUTE_B** callgraph and trusted frozen runtime described here. No target-side process/worker creation, detached child, asynchronous task engine or untrusted-code deserialization is reachable in that graph. Consequently, after the runner has actually reaped its registered target with trustworthy wait4 evidence, there is no source-created target descendant whose continued work is omitted under these premises. This is a narrowly scoped source proof, not a process-tree measurement, hostile-runtime containment guarantee, generic failure-closure approval or dispatcher approval. If these premises cannot be established for a proposed run, HOLD.

## Scope and inspection method

Read actual runner/candidate/B inference/application generator/shared platform/inherited kernel and helper sources listed with hashes below. Static AST import/top-level-form inspection and searches for process/thread/dynamic-code APIs supplemented branch/call-path reading. No framework/project/proposal imports, tests, NN/physics/forward/replay/training or target calls; no sealed/reserved reads. Wrote only this report. All runtime source files plus requirements-v6-lock aggregate to MF550b; the full aggregate binds otherwise unexecuted sibling routes too, while this proof covers only the B branch. Administration/tool/provider CPU is unmetered, never claimed zero.

The stated initial clean50 prefix/step-cap case is not adjudicated here. A step-cap failure with5000completed/FINAL/zero lease can already be settled; that does not establish process topology or authorize recovery. Any new administrative policy still needs its own exact source/raw/ledger review by fresh A/B and Root.

## Explicit process boundary and dynamic import

`scripts/v7_learning_runner.py` TARGETS at20 and validate enforce operation candidate_eval→scripts.v7_candidate_entry with full source/input seals and one exact target spec. Parent run() creates exactly one target via os.fork at261 and execv at274 after affinity, RLIMIT_CPU/RLIMIT_AS, thread environment and GPU-empty settings. The registered command reexecutes this same runner with --child, not --run. Its child() at333 checks active registered ID, current PID/parent PID, permit/spec/source/input identities, then importlib.import_module(TARGETS[spec['operation']]) at351 calls run_one for candidate_eval. This import is a fixed whitelist mapping, not a module name from an artifact. The child path does not call run(), fork, exec or spawn again.

Parent wait4 at280/284 and exception path290 provide actual registered-child termination/reaping and rusage; final receipt records that evidence. wait4 alone does not prove arbitrary descendants absent or charge running orphan descendants. The additional B source graph premise below supplies absence of target-created descendants; an empty active-ID list, reaped dispatcher/runner PID, elapsed wall time or -9 signature does not substitute for it. A parentError, missing/uncertain wait4, inconsistent registry/PID/receipt, still-present registered process or different target remains a separate accounting HOLD.

## B deployment branch and artifact loading

`scripts/v7_candidate_entry.py` actor_from_spec lines61–75 selects ROUTE_B, fixed variant RIDGE/MLP/CELL/SUPPORT_ZERO, verifies artifact SHA, parses json.loads, checks method/zero-scope and calls scripts.v7_b_fit.load_policy. `run_one` lines86–180 enrolls one public training/validation world, builds application, constructs actor+JointEpisode, then synchronously invokes episode.step(actor), journals/fsyncs and writes JSON evidence. There are no external executable names, artifact-selected Python modules, task queues or background submission callbacks. COMPONENT_ZERO is the exact CELL artifact zero/component comparator through SUPPORT_ZERO, not another executable route. Hash-bound spec/artifact/lineage fields remain required; this proof does not grant authority to arbitrary replacement specs.

`scripts/v7_b_fit.py` top-level imports are fractions/gzip/hashlib/json/math/os/pathlib/random only; definitions and finite constants do not invoke fitting. load_policy400–422 reads bytes→SHA→json.loads; validates fixed schema/config/source/seed/support, then returns known constructors. predictor_from_payload256–263 chooses LinearArtifact, MLPArtifact or SupportCellArtifact only. RIDGE is a scalar sum; MLPArtifact in methods/v7_route_b.py uses fixed85→32→16→1 Python lists/sums/ReLU, with no tensor library; CELL170–180 and cell_actor184–212 use scalar dictionary lookups and same synchronous B public helpers. SUPPORT_ZERO returns known Actor or cell_actor with zeroed coefficients/support. JSON contains primitive data; no pickle, torch.load, eval/exec, custom object_hook, import string or executable serialized class is used. deepcopy operates on trusted constructors/primitive public data, not artifact-supplied Python objects.

Counterexample deliberately excluded: fit_one265–397 contains deferred NumPy imports292/326, Torch342, optimizer/training/tensor checks and fitting data traversal. It is not called by load_policy, predictor constructors, Actor or run_one; importing the containing module does not execute that function. Training/start/b_fit is outside this premise. Likewise candidate_entry ROUTE_D83–87 imports load_actor_only and a different checkpoint path; D/PPO/BC serialization/framework behavior is not covered by the B JSON argument. Another branch cannot inherit this single-process certification merely because it shares a file/runner.

## Public helpers and physical wrapper

B.Actor constructs ActorOnlyBaseline AVG_EFT/M0_COMMON, then calls begin_view, candidates, nominal_parent, features/transform and fixed predictor methods in the same Python stack. Imports are fixed project modules: methods.v6_features, baselines.v6_policies, baselines.v5_simple_controls and simulator.v7_public_api. These use stdlib collections/math/json/hashlib/sys plus deterministic scalar/list/dict operations, no process/concurrency APIs or plugin discovery. ThinDecisionView/SharedStepper/CellActor are local class definitions with trusted project bases, not code generators or dynamic executable loading.

JointEpisode → _shared_stepper_class / SharedStepper → V7JointStepper → V7BufferAggregatedStepper → V6Stepper → v5_kernel.Kernel is synchronous advance/callback logic. Public_bridge detaches/validates primitive views; clock_config modifies explicit clock metadata. Kernel uses fractions/deque/copy/hashlib/heapq/json/math/time. A kernel worker/queue/edge is a simulated dictionary/event/FIFO object, not an OS worker process/thread. FIXED and ACTUAL clock choice changes timing metadata/measurement, not process topology. There is no future/async/pool executor, multiprocessing manager, forkserver, resource-tracker worker or daemon initiation in these modules.

## Application/calibration path and import side effects

`simulator/v7_application_workload.py` MEASURED15–22 embeds reference batch CPU/byte constants. build_application27–139 uses public_law/canonical_hash, tagged_uniform/choose and LazyKeyedRadio to construct the synthetic20×10 world; private_config_to_wire142–144 serializes it. The MOBILENET/GRAY name does not call an image model/loader here. No images, model weights, PIL/torchvision, model asset download, calibration script or application measurement execution is reached. The work demands are frozen numbers, not fresh application forwards.

Dependencies v6_workload→v5_workload/v5_kernel and LazyKeyedRadio→v5_workload use stdlib arithmetic/hash/JSON/copy; no external data-driven executable hooks. simulator/__init__.py, baselines/__init__.py and simulator/v7_platform/__init__.py are docstrings only. scripts and methods have no local __init__.py (namespace packages): correct trusted module resolution is therefore a premise. Other reviewed module top levels define constants/classes/functions, finite schema-hash arithmetic and imports; no model construction, I/O worker launch or subprocess dispatch. Exception/finally logging does synchronous filesystem writes, not a helper process.

No B target-side subprocess/Popen/os.system/popen/spawn/fork/exec, multiprocessing/concurrent/threading pool, ctypes/cffi dynamic library/code loader, pickle/dill/joblib loader, eval/exec/compile, plugin entry point or artifact-selected import was found in the traced modules. Runner's deliberate parent fork/exec and whitelisted importlib are the explicit exceptions above. Text-search absence alone is not the proof: the reachable imports, branch constructors, module top-level forms and callback chain explain why similarly named fitting/other-route operations are excluded.

## Runtime trust boundary, threads and HOLD conditions

This conclusion assumes the exact Linux CPython executable/stdlib, import machinery and installed environment remain trusted and match authorized deployment; module lookup resolves to these exact source files; no injected sitecustomize/usercustomize/.pth/import hook/profiling hook, startup environment, LD_PRELOAD/native interposer or malicious replaced executable/extension introduces child creation. Source/input SHA seals and clearing PYTHONPATH/PYTHONOPTIMIZE do not by themselves attest all interpreter/site/native-library bytes or namespace-package resolution. The frozen lock and CPU environment verification receipt record versions/provenance/CPU-only/thread1, not a complete cryptographic attestation of every installed binary/startup file. This static audit did not inspect or execute remote venv internals and does not claim malicious-venv isolation. If credible drift/injection evidence appears, HOLD and inspect exact runtime provenance rather than infer safety from versions alone.

B deployment reaches no NumPy/Torch/Pillow/torchvision execution; their installed presence does not start workers. Trusted CPython stdlib/native modules used here have no requested background process API. One-core affinity and OMP/OPENBLAS/MKL/NUMEXPR/VECLIB thread1/GPU-empty are resource constraints, not proof against spawning. If a trusted native library creates threads, threads share the same process and disappear with it; RLIMIT_CPU is process CPU and affinity applies to inherited scheduling constraints. Detached subprocesses would be materially different and cannot be dismissed as threads. This source path does not request either, and the conclusion is limited to ordinary trusted behavior, not vulnerabilities/adversarial replacement.

Any process-creation addition, package loader/serialization change, non-B policy/operation, unknown artifact/config/source, runtime provenance concern, trustworthy wait4 failure or inconsistent ledger/raw evidence voids this premise and requires new review/HOLD. Named PID absence by itself never reinstates it. Future generic B terminal-capacity continuation must bind this exact report and the hashes below/MF550b, explicitly scope B-only variants/specs and still prove raw journal+before/after ledger/CPU/termination/reservation invariants. This report approves none of that new dispatcher or closure code; exact modified-source A/B review and Root authorization remain mandatory.

## Actual inspected file SHA256 bindings

```json
{
  "scripts/v7_learning_runner.py": "9dbbccd9e59bb3851f4c500a1cce8aee67059090ec4e55eaf5a8ee508ccc71f2",
  "scripts/v7_candidate_entry.py": "35ff44be2d6569c70a6ea36338ee88134476bf0aa4166c6d459d56d2372934c6",
  "scripts/v7_b_fit.py": "e5f86386be6289a0a454deb6c85481749bbfe2d9e4f51bbc7aa7845073cc2d62",
  "methods/v7_route_b.py": "b4b7df0485279a0d7d80eb7c9096fd94a6addba288fc243bd057de8fe5a36a14",
  "methods/v6_features.py": "826ac0dbdb675f7ffa6ee6e5af58e3a9e529e5af53983219de8b954db251867d",
  "baselines/v6_policies.py": "963ceb9cbdbb8452dfcc714114bc683df0ec3a3a79fb582e60f5b6ae047b4903",
  "baselines/v5_simple_controls.py": "6468e423eb84ac2dd6802841fa7816eab1a6cd78a96ab4eb9ce22a7143b5b84f",
  "simulator/v7_application_workload.py": "db597b2ed35d1774672dbf5c8991ce00aaca9fbb388dbdf5a6589f32b9bb451b",
  "simulator/v7_platform/stepping.py": "4c6aa204446f8e271d14c485b3e248bcce2708c2d73edf352cd75f84fbdf9f02",
  "simulator/v7_platform/public_bridge.py": "5b6a3f36436253e44d7e20b4502d24cd3938de125be341eb3432e44c04385f06",
  "simulator/v7_platform/actor_only_baseline.py": "15a485edc6c71ea85e8a5d7f9e7632d48f25012e53951c5436dcc4053a382b16",
  "simulator/v7_platform/clock_config.py": "78f9e4a61208c437f2494bcbc3ef6c872dea835e381db253b5548a4778fd640c",
  "simulator/v7_joint_env.py": "52ee845206e14eb9a9a35e085c3bfccde8a4f45293e96fb5c6aa931e29de3c57",
  "simulator/v7_fast.py": "a51bd784f7cffee1f952e72c341dd8aed0c95e3615ed188ff64a8b3cf3dfef01",
  "simulator/v6_env.py": "895f0ca4e06b59f1052eba5d3568afe8edfa1230863d895766f2aebaa7bd4d6c",
  "simulator/v5_kernel.py": "8fc640da04f988c8265e8e30d3b04684433784662d6057b2bda50cbd3fb4e394",
  "simulator/v6_workload.py": "b20a15592f67ab9ffa6102394eca5b12196ea1b19c7ef2322f78f7c2026cf1cd",
  "simulator/v5_workload.py": "b2740a9bba830ff385273b1591883e95f3feae8838ba0d715f5783c69a196534",
  "simulator/v7_lazy_radio.py": "cf44d2bea66953dcd155b5867b7c2fc3d7c9ee4a5299826f94ea19568295ef41",
  "simulator/v7_public_api.py": "575c98703135b5da8633fc24b89e34a8bce9d9a5cd011feab3ec4a61a694bf79",
  "simulator/__init__.py": "d4b555e0ec297c500d3946f9b7da35ed24c785cef761f636c79b89cea3bc0a82",
  "baselines/__init__.py": "513327d75370bf281ec96525261a422502f514c5fda8684eca7716f83ce323f1",
  "simulator/v7_platform/__init__.py": "293f9c22bbf94d8ad24e1ee81c13c6db29798f3ac49fa765315341e2b848fde7",
  "requirements-v6-lock.txt": "515c10bcbefc2dbeb5093fdf7e33736109e171cf66a620a14e4127d10fa60ce7",
  "requirements-v7-app-lock.txt": "65ad303af76713f14e722a1f26b29dbce822b819eddf1cf2f03b9e7bf60c587e",
  "logs/v7/app_env_setup_1/cpu_environment_verified.json": "386fb01186acbfe928c83fddfda179bdd8d5e5b58f2d62b32157f4c25fea97a9"
}
```
