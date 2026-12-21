# CI-B049 exact-SHA full integration gates

Candidate repository: gattomarcomix/FloppyC
Candidate branch: ci/group-b-platform-native
Candidate SHA: af9c91ad9d6aad17db45b97d2ff2f5a84b5c211b
Immediate parent SHA: e7fde9e0f222b98c2991da2b604ed7d80fc4f679
Paired PERF verifier SHA: ce0f5daa701256eaae807bf0f8b4e63bd6cfd75e

This request runs the full 9-workload × 4-mode paired PERF comparison and the full exact-SHA ASan+UBSan suite in all four canonical modes. PERF uses five measured repetitions plus warm-up, identical runner/toolchain/flags, no TREE, no fallback, and memo disabled. Any individual cell regression greater than 5% is a hard FAIL. Missing, incomparable or invalid evidence is BLOCKED, never PASS.

R3 is a separate FC008 exact-SHA gate. This workflow does not claim or infer R3 PASS. Promotion remains withheld regardless of SAN/PERF subgate result until R3 PASS and explicit LINE 0 designation are recorded.
