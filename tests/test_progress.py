import unittest

from machine_school.progress import DIMENSIONS, score_profile, suggest_rank, validate_profile_dimensions


class ProgressTests(unittest.TestCase):
    def test_null_rank_without_evidence(self):
        self.assertEqual(suggest_rank(0, 0, 0), "Null")

    def test_operator_rank_from_points_and_proofs(self):
        self.assertEqual(suggest_rank(55, 6, 0), "Operator")

    def test_capstone_gate_blocks_builder(self):
        self.assertEqual(suggest_rank(150, 15, 0), "Mechanist")
        self.assertEqual(suggest_rank(150, 15, 1), "Builder")

    def test_score_profile_counts_evidence(self):
        profile = {
            "handle": "test",
            "rank": "Apprentice",
            "dimensions": {
                "Programming": 20,
                "Linux and Operating Systems": 15,
                "Research and Technical Writing": 10,
            },
            "proofs": [{"title": "one"}, {"title": "two"}, {"title": "three"}],
            "capstones": [],
        }
        summary = score_profile(profile)
        self.assertEqual(summary["handle"], "test")
        self.assertEqual(summary["proof_count"], 3)
        self.assertEqual(summary["total_points"], 45)

    def test_validate_profile_dimensions_rejects_unknown_dimension(self):
        profile = {
            "dimensions": {dimension: 0 for dimension in DIMENSIONS},
        }
        profile["dimensions"]["Unknown Dimension"] = 1

        errors = validate_profile_dimensions(profile)

        self.assertTrue(any("unknown dimensions" in error for error in errors))

    def test_validate_profile_dimensions_rejects_missing_dimension(self):
        profile = {
            "dimensions": {dimension: 0 for dimension in DIMENSIONS},
        }
        del profile["dimensions"]["Programming"]

        errors = validate_profile_dimensions(profile)

        self.assertTrue(any("missing dimensions" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
