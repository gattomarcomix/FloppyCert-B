#!/usr/bin/env python3
"""FC011 unit checks. No network."""
import pathlib
import re
import unittest
from unittest.mock import patch
import fc011_remote_exec as worker

SRC = pathlib.Path(__file__).with_name("fc011_remote_exec.py").read_text(encoding="utf-8")
WORKFLOW = pathlib.Path(__file__).parents[1] / ".github" / "workflows" / "fc011-devtest.yml"
WORKFLOW_SRC = WORKFLOW.read_text(encoding="utf-8")


class FC011Test(unittest.TestCase):
    def test_authorized_dev_test_allowed(self):
        self.assertIn("winapi_smoke", worker.DEV_TEST_SELECTORS)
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
        request = dict(service="CERT", sha="a"*40, parent_sha="b"*40,
                       gates=["R3", "SAN", "PERF"])
        with patch.object(worker, "CERT_DISPATCH_MODE", "direct_gates"), \
                patch.dict("os.environ", {"FC008_OWNER_APPROVED": "true"}), \
                patch.object(worker, "root", "/repos/test", create=True), \
                patch.object(worker, "token", "mock", create=True), \
                patch.object(worker, "api", return_value={"_status": 204}) as api:
            result = worker.dispatch(request)
        self.assertEqual(result["_status"], 204)
        self.assertEqual(api.call_count, 3)
        for call, gate in zip(api.call_args_list, request["gates"]):
            method, path, token, body = call.args
            self.assertEqual(method, "POST")
            self.assertTrue(path.endswith(worker.GATES[gate] + "/dispatches"))
            self.assertEqual(token, "mock")
            self.assertEqual(body["inputs"]["source_sha"], request["sha"])
            if gate == "PERF":
                self.assertEqual(body["inputs"]["parent_sha"], request["parent_sha"])

    def test_cert_dispatch_requires_explicit_owner_poll(self):
        with patch.object(worker, "CERT_DISPATCH_MODE", "direct_gates"), \
                patch.dict("os.environ", {"FC008_OWNER_APPROVED": "false"}), \
                patch.object(worker, "api") as api:
            with self.assertRaises(RuntimeError):
                worker.dispatch({"service": "CERT"})
            api.assert_not_called()

    def test_historical_dev_test_workflow_revision_is_pinned(self):
        evidence = SRC.split("def evidence", 1)[1].split("def reconcile", 1)[0]
        self.assertIn('r["worker_workflow_sha"] = worker_workflow_sha', evidence)
        self.assertIn('worker_workflow_sha=worker_workflow_sha', evidence)
        self.assertIn("FC011_WORKFLOW_REVISION_MISMATCH", evidence)
        self.assertIn("unverified DEV_TEST revision", evidence)
        request = dict(service="DEV_TEST", sha="a"*40, id="test",
                       dispatched_at="2026-01-01T00:00:00Z", worker_workflow_sha="old")
        with patch.object(worker, "runs", return_value=[{"head_sha": "b"*40}]), \
                patch.object(worker, "root", "/repos/test", create=True), \
                patch.object(worker, "token", "mock", create=True), \
                patch.object(worker, "api", return_value={"sha": "different"}):
            with self.assertRaisesRegex(RuntimeError, "FC011_WORKFLOW_REVISION_MISMATCH"):
                worker.evidence(request)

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
