# CI-B054 — exact-SHA full integration gates

Candidate: gattomarcomix/FloppyC `ci/group-b-platform-native` @ `548e4cd61ea833928c5370070d49b8958232a3b5`.
Immediate parent: `806114710977d1a7b4a1b7abe0ba5038afc60f3c`.
R3: PASS, run `50928936350`, job `157216090214`.

## Required gates
- Exact candidate checkout and exact immediate-parent checkout.
- Full ASan+UBSan build and complete configured suite with SQLite enabled, in LINEAR OFF/ON and BYTECODE OFF/ON.
- Paired canonical PERF: nine workloads × four modes, five measured runs plus warm-up, no memo, no fallback, TREE disabled; hard FAIL for any cell >5%.
- PERF baseline must be the exact immediate parent. Do not substitute a different baseline or synthesize parent measurements.

## Known parent blocker
The immediate parent B053 (`806114710977d1a7b4a1b7abe0ba5038afc60f3c`) failed exact R3 GCC build (run `50928435122`) because it referenced `BabyPosixFdAcquireNativeLease` without exporting/declaring that API. B054 adds the public lease implementation/declaration. If the exact parent build still fails, record paired PERF as BLOCKED and preserve the build log; do not claim PASS or use an unrelated baseline. Continue the exact-SHA candidate SAN suite independently.

## Disposition
No merge or promotion requested. Overall CI-B054 cannot PASS unless both paired PERF and full SAN PASS. Preserve raw evidence, GATE.json, REPORT.md and SHA256SUMS.txt under `verification/ci_b054/<candidate>/run-<id>/`. No ZIP.
