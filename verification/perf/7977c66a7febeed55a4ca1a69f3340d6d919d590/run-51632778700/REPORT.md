# Paired canonical PERF evidence

Parent: a537e451c2279d658a6f7a61fa6dafd6c509a3b6
Candidate: 7977c66a7febeed55a4ca1a69f3340d6d919d590
Workloads/modes/cells: 9 x 4 = 36
Runs: one warm-up + five paired batches per side; each batch >=1.0s; same-binary A/A control required
Threshold: any per-cell regression >5% is FAIL
Unit tests: PASS (rc=0)
Paired PERF: PASS (rc=0)
Overall: PASS; promotion withheld.
Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/51632778700
