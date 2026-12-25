# Paired canonical PERF evidence

Parent: 280458de97f32be83debd7158a5852f4036970c0
Candidate: 8e43a06832cd5830a831b73a254364583136cb45
Workloads/modes/cells: 9 x 4 = 36
Runs: one warm-up + five paired batches per side; each batch >=1.0s; same-binary A/A control required
Threshold: any per-cell regression >5% is FAIL
Unit tests: PASS (rc=0)
Paired PERF: FAIL (rc=1)
Overall: FAIL; promotion withheld.
Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/51808886938
