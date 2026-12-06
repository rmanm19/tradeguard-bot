"""Ensure the offline suite is independent of free-mode CI configuration."""
import os
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SELFTEST = ROOT / "tradeguard-pro" / "selftest_offline.py"


class OfflineSelftestEnvironmentTest(unittest.TestCase):
    def test_free_mode_environment_does_not_affect_selftest(self):
        for mode, until in (("0", ""), ("1", "2020-01-01"),
                            ("1", "2099-01-01")):
            with self.subTest(mode=mode, until=until):
                env = os.environ.copy()
                env.update(FREE_MODE=mode, FREE_MODE_UNTIL=until)
                result = subprocess.run(
                    [sys.executable, str(SELFTEST)], cwd=ROOT, env=env,
                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                    text=True, timeout=60,
                )
                self.assertEqual(result.returncode, 0, result.stdout[-8000:])
                self.assertNotIn("::error title=بدون توکن", result.stdout)


if __name__ == "__main__":
    unittest.main()
