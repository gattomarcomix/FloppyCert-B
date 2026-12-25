# Paired canonical PERF evidence

Parent: 9f555bd835d227b37563c02623272d5b3a1bd085
Candidate: 6a83f74147b8618eb8a8c2a16742f55b9a9df40d
Workloads/modes/cells: 9 x 4 = 36
Runs: one warm-up + five paired batches per side; each batch >=1.0s; same-binary A/A control required
Threshold: any per-cell regression >5% is FAIL
Unit tests: PASS (rc=0)
Paired PERF: PASS (rc=0)
Overall: PASS; promotion withheld.
Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/51738494139
