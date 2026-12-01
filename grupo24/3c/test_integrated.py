import hashlib
import tempfile
import unittest

import integrated_benchmark
import migrate_legacy_modules


EXPECTED_OUTPUT_SHA256 = "ba62436e7f47d5233b39c9cfc04acb59d07632726389c258e65f09beba03abd3"
BASELINE_TOTAL = 44225


class IntegratedBenchmarkTests(unittest.TestCase):
    def test_automated_menu_output_is_stable(self):
        result = integrated_benchmark.run_integrated(max_instructions=2000000)
        self.assertTrue(result["halted"])
        self.assertEqual(len(result["output"].splitlines()), 54)
        self.assertEqual(hashlib.sha256(result["output"].encode()).hexdigest(),
                         EXPECTED_OUTPUT_SHA256)
        self.assertLessEqual(result["total"], BASELINE_TOTAL)

    def test_all_legacy_modules_have_executable_migrated_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            result = migrate_legacy_modules.run_migration(directory)
        self.assertEqual(result["count"], 37)
        self.assertTrue(result["halted"])


if __name__ == "__main__":
    unittest.main()
