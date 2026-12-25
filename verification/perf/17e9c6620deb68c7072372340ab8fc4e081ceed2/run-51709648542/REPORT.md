# Paired canonical PERF evidence

Parent: 2d4a0ea09969817435d742f5c588f859ace542b2
Candidate: 17e9c6620deb68c7072372340ab8fc4e081ceed2
Workloads/modes/cells: 9 x 4 = 36
Runs: one warm-up + five paired batches per side; each batch >=1.0s; same-binary A/A control required
Threshold: any per-cell regression >5% is FAIL
Unit tests: PASS (rc=0)
Paired PERF: PASS (rc=0)
Overall: PASS; promotion withheld.
Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/51709648542
