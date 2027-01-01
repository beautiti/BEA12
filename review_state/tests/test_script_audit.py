import unittest

from scripts.deep_script_audit import disposition


class TestClassification(unittest.TestCase):
    def test_proof_requires_every_gate(self):
        self.assertEqual(disposition("passed", "passed", True, True), "proved")

    def test_missing_test_does_not_prove_script(self):
        self.assertEqual(disposition("passed", "not_configured", True, True), "needs_proof")

    def test_codeql_alert_blocks_proof(self):
        self.assertEqual(disposition("passed", "passed", False, True), "needs_proof")

    def test_missing_attestation_blocks_proof(self):
        self.assertEqual(disposition("passed", "passed", True, False), "needs_proof")
