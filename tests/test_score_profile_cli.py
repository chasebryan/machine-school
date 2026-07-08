import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from machine_school.progress import DIMENSIONS


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "score_profile.py"
EXAMPLE = ROOT / "examples" / "machine-profile.example.json"


def profile_with_dimensions() -> dict[str, object]:
    return {
        "handle": "cli-test",
        "rank": "Null",
        "dimensions": {dimension: 0 for dimension in DIMENSIONS},
        "proofs": [],
        "capstones": [],
    }


class ScoreProfileCliTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_default_output_is_readable(self):
        result = self.run_cli(str(EXAMPLE))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Machine School profile: example-learner", result.stdout)
        self.assertIn("Suggested rank: Operator", result.stdout)

    def test_json_output(self):
        result = self.run_cli("--json", str(EXAMPLE))

        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads(result.stdout)
        self.assertEqual(summary["handle"], "example-learner")
        self.assertEqual(summary["suggested_rank"], "Operator")

    def test_markdown_output(self):
        result = self.run_cli("--markdown", str(EXAMPLE))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("# Machine Profile Score", result.stdout)
        self.assertIn("| Suggested rank | Operator |", result.stdout)

    def test_unknown_dimension_fails(self):
        profile = profile_with_dimensions()
        profile["dimensions"]["Bad Dimension"] = 1

        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".json") as handle:
            json.dump(profile, handle)
            handle.flush()
            result = self.run_cli(handle.name)

        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown dimensions", result.stderr)

    def test_missing_dimension_fails(self):
        profile = profile_with_dimensions()
        del profile["dimensions"]["Programming"]

        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".json") as handle:
            json.dump(profile, handle)
            handle.flush()
            result = self.run_cli(handle.name)

        self.assertEqual(result.returncode, 1)
        self.assertIn("missing dimensions", result.stderr)


if __name__ == "__main__":
    unittest.main()
