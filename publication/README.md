# V6 runtime publication

Explicit user authorization on 2026-12-05 covers completed V6 runtime code, actual MLP/PPO training evidence, results, and independent negative reviews on YunQipao/Offloading_test.

This publication snapshot preserves private checkpoint `2ebe1bcb93540e9729028e8549e00437dec964fb` without publishing its private intermediate Git history. It descends from the previously published source checkpoint. Three >200 MB progress logs are represented as lossless `.jsonl.gz` files; all other snapshot files retain their original contents except these publication annotations. SHA-256 and sizes are in `V6_RUNTIME_ARCHIVE.json`. Run `python3 publication/restore_v6_logs.py` to restore and verify the original paths before reading logs with existing analysis scripts. This is file restoration, not a model run or experiment. Private originals remain untouched.

Read [V6_REPORT.md](../V6_REPORT.md) for results and limitations. No GO-CONFIRM or GO-SCALE was obtained. Broad A-QN1 remains INCONCLUSIVE. Publication opens no scientific execution, confirmation, scaling, training, or budget gate. No sealed confirmation payloads or user-supplied licensed papers were added. Earlier private/default-publication statements describe the historical checkpoint; this authorization covers only these completed results, not future findings.
