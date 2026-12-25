# Paired canonical PERF evidence

Parent: 59a86d58309396025fb5d83face3ab5372ecd842
Candidate: 48e8015ad99af89841262d2eb1a932190f4dee3f
Workloads/modes/cells: 9 x 4 = 36
Runs: one warm-up + five paired batches per side; each batch >=1.0s; same-binary A/A control required
Threshold: any per-cell regression >5% is FAIL
Unit tests: PASS (rc=0)
Paired PERF: PASS (rc=0)
Overall: PASS; promotion withheld.
Workflow: https://github.com/gattomarcomix/FloppyCert-B/actions/runs/51738450786
