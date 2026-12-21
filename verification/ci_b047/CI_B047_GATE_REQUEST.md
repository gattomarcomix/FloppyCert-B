21/12/2026 21:40 Europe/Rome
# CI-B047 exact-SHA full gate request

Parent: 38ed7479b61698de620fb039a9821b1147e841c5
Candidate: 6b6eeb013342a865b47df939a3ae9e779dbca598
Candidate immediate parent must equal the parent SHA above.
Verifier/tool commit: gattomarcomix/FloppyC ce0f5daa701256eaae807bf0f8b4e63bd6cfd75e

Required:
1. Run verifier unit tests.
2. Run full exact-candidate ASan+UBSan over Linear OFF/ON and Bytecode OFF/ON with strict LSan enabled.
3. Run paired representative PERF on the exact parent and candidate, same runner/toolchain/flags/runner instance: nine canonical workloads, four modes, five measured repetitions plus warm-up, no memo, no fallback, TREE disabled.
4. Verify all 36 cells; any per-cell regression >5% is hard FAIL. Missing or incomparable evidence is BLOCKED.
5. Commit raw JSON, metadata, report, CSV, SAN logs, GATE.json and SHA256 manifest into verification/ci_b047. No ZIP.

Existing R3 exact candidate PASS: FloppyCert-B run 50869145578 / job 157011099613. Do not substitute reduced SAN or Fibonacci smoke PERF.
