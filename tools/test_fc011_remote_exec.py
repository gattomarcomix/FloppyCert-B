#!/usr/bin/env python3
"""FC011 unit checks. No network."""
import pathlib
import re
import unittest

SRC = pathlib.Path(__file__).with_name("fc011_remote_exec.py").read_text(encoding="utf-8")
WORKFLOW = pathlib.Path(__file__).parents[1] / ".github" / "workflows" / "fc011-devtest.yml"
WORKFLOW_SRC = WORKFLOW.read_text(encoding="utf-8")


class FC011Test(unittest.TestCase):
    def test_authorized_dev_test_allowed(self):
        self.assertIn('"winapi_smoke"', SRC)
        self.assertIn("unsupported_test", SRC)

    def test_missing_sha_is_a_hold(self):
        self.assertIn('missing_or_invalid_sha', SRC)
        self.assertRegex(SRC, r'not re\.fullmatch\("\[0-9a-f\]\{40\}"')

    def test_cert_requires_three_gates(self):
        self.assertIn("missing_gates_or_ambiguous_cert", SRC)
        self.assertIn('"R3"', SRC)
        self.assertIn('"SAN"', SRC)
        self.assertIn('"PERF"', SRC)

    def test_cert_dispatch_uses_owner_approved_workflow_token(self):
        dispatch = SRC.split("def dispatch", 1)[1].split("def process", 1)[0]
        self.assertIn('"/actions/workflows/" + GATES[gate] + "/dispatches"', dispatch)
        self.assertIn('"gate_dispatches"', dispatch)
        self.assertNotIn("FC008_OWNER_TOKEN", SRC)

    def test_cert_dispatch_requires_explicit_owner_poll(self):
        self.assertIn('FC008_OWNER_APPROVED', SRC)
        self.assertIn('owner_poll_required', SRC)
        self.assertNotIn('FC008_OWNER_TOKEN', SRC)

    def test_historical_dev_test_workflow_revision_is_pinned(self):
        evidence = SRC.split("def evidence", 1)[1].split("def reconcile", 1)[0]
        self.assertIn('r["worker_workflow_sha"] = worker_workflow_sha', evidence)
        self.assertIn('worker_workflow_sha=worker_workflow_sha', evidence)
        self.assertIn("FC011_WORKFLOW_REVISION_MISMATCH", evidence)
        self.assertNotIn("unverified DEV_TEST revision", evidence)

    def test_winapi_uses_canonical_cmake_and_fault_injection_targets(self):
        self.assertIn("-DWINAPI_THREADS=ON", WORKFLOW_SRC)
        self.assertIn("-DWINAPI_SHMEM=ON", WORKFLOW_SRC)
        self.assertIn("-DBUILD_TESTING=ON", WORKFLOW_SRC)
        self.assertIn("--target winapi", WORKFLOW_SRC)
        self.assertIn("cmake --build", WORKFLOW_SRC)
        self.assertIn("ctest --test-dir", WORKFLOW_SRC)
        self.assertIn('"fault_injection": True', WORKFLOW_SRC)
        self.assertNotIn("find . -type f -name '*.o'", WORKFLOW_SRC)
        self.assertNotIn("winapi/tests/smoke.c", WORKFLOW_SRC)

    def test_winapi_build_link_runtime_outcomes_are_separate(self):
        for step in ("winapi_configure", "winapi_build", "winapi_link", "winapi_runtime"):
            self.assertIn("id: " + step, WORKFLOW_SRC)
        self.assertIn('"build_status": stages["build"]', WORKFLOW_SRC)
        self.assertIn('"link_status": stages["link"]', WORKFLOW_SRC)
        self.assertIn('"runtime_status": stages["runtime"]', WORKFLOW_SRC)
        self.assertIn("winapi-result.json", WORKFLOW_SRC)

    def test_no_silent_dispatch_without_sha(self):
        process = SRC.split("def process", 1)[1]
        self.assertLess(process.find("missing_or_invalid_sha"), process.find("dispatch(r)"))


if __name__ == "__main__":
    unittest.main()
