# CI-B054 — canonical paired PERF against the last qualified ancestor baseline

Candidate: gattomarcomix/FloppyC `ci/group-b-platform-native` @ `548e4cd61ea833928c5370070d49b8958232a3b5`.
Immediate parent: `806114710977d1a7b4a1b7abe0ba5038afc60f3c` (CI-B053; exact R3 GCC build failed).
Authorized comparison baseline: CI-B050 `904a020208737a0b73dfad4ef1d96aec89c80f41`, exact R3 PASS run `50906834693`.
Candidate exact R3 PASS: run `50928936350`.

## Why CI-B050 is the baseline
CI-B053 is not buildable, so it cannot produce valid paired timing data. CI-B050 is the last R3-qualified ancestor baseline before CI-B051/B052/B053/B054 in the Group-B chain. CI-B051's gate recorded real baseline measurements for B050, but B051 itself failed PERF and SAN; those failures do not make B051 a valid performance baseline. This gate freshly rebuilds and measures B050 and B054 on the same runner, using identical canonical manifest, runner, compiler, flags and execution profile. It does not claim that B050 is the immediate parent.

## Mandatory PERF contract
- 9 canonical workloads × 4 modes = 36 cells.
- Five measured repetitions and one warm-up per mode/case.
- GCC O2; memo disabled; fallback disabled; TREE disabled.
- Exact baseline and candidate SHAs, same runner/OS, compiler/version, build flags, manifest SHA and runner blob SHA.
- Any individual candidate regression strictly greater than 5% is hard FAIL.
- Missing, malformed, non-comparable or unbuildable evidence is BLOCKED, never PASS.
- Candidate immediate parent and baseline ancestry must both be verified. No substitution outside this declared ancestor.

## SAN
The separate exact-SHA full ASan+UBSan integration gate for B054 remains run `50931988079`; it must finish and commit its GATE.json, report and SHA256 manifest. Reduced SAN smoke is not accepted.

## Disposition
No merge, integration baseline update or promotion. Combine this PERF result with the separate full SAN result only after both evidence sets are committed and independently reviewed.
