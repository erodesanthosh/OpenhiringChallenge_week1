"""Automated unit tests for Domain 1 Week 1 exercises."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from day2_env_check import collect_environment_report
from day3_variables_datatypes_io import parse_product_record, summarize_types_and_metrics
from day4_conditionals_loops import (
    exercise_1_classify_model_score,
    exercise_2_count_valid_samples,
    exercise_3_moving_average,
    exercise_4_gradient_descent_steps,
    exercise_5_confusion_matrix_summary,
)


class TestDomain1Week1(unittest.TestCase):
    def test_env_report_contains_python_and_git(self) -> None:
        report = collect_environment_report()
        self.assertIn("python_version", report)
        self.assertIn("numpy", report["required_packages"])
        self.assertIn("pandas", report["required_packages"])

    def test_parse_and_summarize_product_records(self) -> None:
        rec = parse_product_record("amz-01", "electronics", "1999.0", "4.5", "100", "yes")
        self.assertEqual(rec.product_id, "AMZ-01")
        self.assertEqual(rec.category, "Electronics")
        self.assertTrue(rec.in_stock)
        summary = summarize_types_and_metrics([rec])
        self.assertEqual(summary["count"], 1)
        self.assertEqual(summary["avg_price_inr"], 1999.0)

    def test_invalid_rating_raises(self) -> None:
        with self.assertRaises(ValueError):
            parse_product_record("amz-02", "books", "100", "5.5", "10", "yes")

    def test_exercise_1_tiers(self) -> None:
        self.assertEqual(exercise_1_classify_model_score(0.95), "Production Ready")
        self.assertEqual(exercise_1_classify_model_score(0.80), "Strong Baseline")
        self.assertEqual(exercise_1_classify_model_score(0.65), "Needs Tuning")
        self.assertEqual(exercise_1_classify_model_score(0.40), "Underperforming")

    def test_exercise_2_sample_audit(self) -> None:
        res = exercise_2_count_valid_samples([1.0, None, 15.0, -2.0, 5.0], 0.0, 10.0)
        self.assertEqual(res, {"valid": 2, "missing": 1, "out_of_range": 2})

    def test_exercise_3_moving_average(self) -> None:
        self.assertEqual(exercise_3_moving_average([2.0, 4.0, 6.0, 8.0], 2), [3.0, 5.0, 7.0])

    def test_exercise_4_gradient_descent(self) -> None:
        x_min, steps = exercise_4_gradient_descent_steps(start_x=10.0, learning_rate=0.1)
        self.assertAlmostEqual(x_min, 3.0, places=3)
        self.assertGreater(steps, 0)

    def test_exercise_5_confusion_matrix(self) -> None:
        res = exercise_5_confusion_matrix_summary([1, 0, 1, 0], [1, 0, 0, 0])
        self.assertEqual(res, {"tp": 1, "fp": 0, "tn": 2, "fn": 1, "accuracy": 0.75})


if __name__ == "__main__":
    unittest.main()
