# Paired canonical PERF evidence

Parent: 446fa5654d6156924bb17552558122d4dea3e0c8
Candidate: dba25c7be50c11b41e64f18854df56d719e674b6
Workloads/modes/cells: 9 x 4 = 36
Runs: one warm-up + five paired batches per side; each batch >=1.0s; same-binary A/A control required
Threshold: any per-cell regression >5% is FAIL
Unit tests: PASS (rc=0)
Paired PERF: PASS (rc=0)
Overall: PASS; promotion withheld.
Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/51530324094
