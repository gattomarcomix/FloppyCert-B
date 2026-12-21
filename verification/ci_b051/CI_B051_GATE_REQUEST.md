# CI-B051 — exact-SHA full integration gates request

Status: REQUESTED — no promotion authorized.

## Candidate identity
- Repository: gattomarcomix/FloppyC
- Branch: `ci/group-b-platform-native`
- Candidate: `93e01b0fd3c6f32177f8d6740754715c410dafd1`
- Immediate parent: `904a020208737a0b73dfad4ef1d96aec89c80f41`
- Scope: `posix/posix_stat.c`, `tests/posix/fd_reuse.c`
- Candidate is exactly one commit ahead of the parent; no other paths are in the diff.

## Existing R3 evidence (exact SHA)
- Parent R3: FloppyCert-B run `50906834693`, job `157141088589` — SUCCESS.
- Candidate R3: FloppyCert-B run `50918971518`, job `157182594150` — SUCCESS.
- Candidate checkout identity, source-tree encryption/decryption integrity and GCC real-source build passed.

## Required gates
This is a product-source integration candidate, not development-only work. Under the user's Rev.2 / FCP v1.7 direction:
1. Full ASan+UBSan suite is mandatory for integrators, including LINE 0 and PLAN 002.A–C. Build with SQLite enabled and execute all configured tests in all four axes: LINEAR OFF/ON and BYTECODE OFF/ON. Reduced three-case sanitizer smoke is not accepted.
2. Paired canonical PERF is mandatory before promotion: exact immediate parent vs candidate; identical runner, manifest, compiler and host; one warm-up plus at least five measured runs; nine canonical workloads × four execution modes = 36 cells; memo disabled, fallback disabled, TREE disabled. Any per-cell regression greater than 5% is a hard FAIL. Missing or non-comparable cells are BLOCKED, never PASS.
3. Keep the candidate SHA immutable and record raw JSON, logs, metadata, per-cell CSV, gate JSON, report and SHA256 manifest in this repository. No ZIP and no product-source mutation by this gate workflow.

## Workflow
`.github/workflows/ci-b051-full-gates.yml` runs only after this request file is committed to FloppyCert-B/main. It pins parent, candidate and verifier-tool SHAs, checks the candidate's immediate parent and matching benchmark assets, runs full SAN and paired PERF, records evidence and withholds promotion.

## Disposition
R3 is already PASS and is not repeated or inferred as SAN/PERF. Do not merge or promote CI-B051 until the full SAN and paired PERF evidence are both PASS and LINE 0 has reviewed the exact evidence.
