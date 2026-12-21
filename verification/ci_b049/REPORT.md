# CI-B049 exact-SHA gate evidence

- Parent: `e7fde9e0f222b98c2991da2b604ed7d80fc4f679`
- Candidate: `af9c91ad9d6aad17db45b97d2ff2f5a84b5c211b`
- R3: separate exact-SHA dispatch; see r3.status in GATE.json (no PASS inferred here)
- Verifier unit tests: PASS (rc=0)
- Paired PERF: FAIL (9 × 4 = 36 cells, hard fail >5%)
- Full ASan+UBSan: FAIL (build rc=0, suite rc=1)
- SAN/PERF subgate: FAIL; R3 remains a separate required gate; promotion withheld.
- Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/50895529524
