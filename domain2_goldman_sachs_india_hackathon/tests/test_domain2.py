"""Automated unit tests for Domain 2 Week 1 exercises."""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from day2_ide_runtime_git_check import collect_dev_environment
from day3_variables_datatypes_io import format_ledger_summary, parse_transaction_line
from day4_conditionals_loops import (
    exercise_1_tiered_transaction_fee,
    exercise_2_max_single_trade_profit,
    exercise_3_binary_search_first_ge,
    exercise_4_validate_balanced_brackets,
    exercise_5_compound_growth_schedule,
)


class TestDomain2Week1(unittest.TestCase):
    def test_dev_environment_info(self) -> None:
        info = collect_dev_environment()
        self.assertIn("python_version", info)
        self.assertNotEqual(info["git_version"], "NOT INSTALLED")

    def test_transaction_parsing_and_summary(self) -> None:
        txn = parse_transaction_line("txn-10 | gs-01 | 500.555 | settled | 0")
        self.assertEqual(txn.txn_id, "TXN-10")
        self.assertEqual(txn.amount_inr, Decimal("500.56"))
        self.assertTrue(txn.settled)
        summary = format_ledger_summary([txn])
        self.assertIn("Settled: INR 500.56", summary)

    def test_exercise_1_tiered_fee(self) -> None:
        self.assertEqual(exercise_1_tiered_transaction_fee(500.0), 7.5)
        self.assertEqual(exercise_1_tiered_transaction_fee(5000.0, is_priority=True), 75.0)
        self.assertEqual(exercise_1_tiered_transaction_fee(20000.0), 100.0)

    def test_exercise_2_max_profit(self) -> None:
        self.assertEqual(exercise_2_max_single_trade_profit([7.0, 1.0, 5.0, 3.0, 6.0, 4.0]), 5.0)
        self.assertEqual(exercise_2_max_single_trade_profit([9.0, 7.0, 4.0, 1.0]), 0.0)

    def test_exercise_3_binary_search(self) -> None:
        self.assertEqual(exercise_3_binary_search_first_ge([10, 20, 30, 40], 25), 2)
        self.assertEqual(exercise_3_binary_search_first_ge([10, 20, 30, 40], 50), -1)

    def test_exercise_4_brackets(self) -> None:
        self.assertTrue(exercise_4_validate_balanced_brackets("({[]})"))
        self.assertFalse(exercise_4_validate_balanced_brackets("([)]"))

    def test_exercise_5_compound_growth(self) -> None:
        sched = exercise_5_compound_growth_schedule(1000.0, 10.0, 2)
        self.assertEqual(sched, [(1, 1100.0), (2, 1210.0)])


if __name__ == "__main__":
    unittest.main()
