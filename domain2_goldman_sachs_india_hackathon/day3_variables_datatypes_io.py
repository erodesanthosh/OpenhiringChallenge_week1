"""Day 3: Variables, data types, Decimal precision, and structured I/O exercises."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class LedgerTransaction:
    """Strongly typed representation of a financial settlement record."""

    txn_id: str
    account_code: str
    amount_inr: Decimal
    settled: bool
    retry_count: int


def parse_transaction_line(line: str) -> LedgerTransaction:
    """Parse a pipe-delimited transaction record into typed Python values."""
    parts = [segment.strip() for segment in line.split("|")]
    if len(parts) != 5:
        raise ValueError(f"Expected 5 pipe-separated fields, got {len(parts)}")

    txn_id, account_code, raw_amount, raw_settled, raw_retries = parts
    if not txn_id or not account_code:
        raise ValueError("txn_id and account_code must be non-empty")

    amount_inr = Decimal(raw_amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if amount_inr <= Decimal("0.00"):
        raise ValueError("amount_inr must be positive")

    settled_norm = raw_settled.lower()
    if settled_norm in {"settled", "true", "yes", "1"}:
        settled = True
    elif settled_norm in {"pending", "false", "no", "0"}:
        settled = False
    else:
        raise ValueError(f"Invalid settlement flag: {raw_settled!r}")

    retry_count = int(raw_retries)
    if retry_count < 0:
        raise ValueError("retry_count cannot be negative")

    return LedgerTransaction(
        txn_id=txn_id.upper(),
        account_code=account_code.upper(),
        amount_inr=amount_inr,
        settled=settled,
        retry_count=retry_count,
    )


def format_ledger_summary(transactions: list[LedgerTransaction]) -> str:
    """Format parsed transactions and type diagnostics into a readable report."""
    if not transactions:
        raise ValueError("transactions cannot be empty")

    total_settled = sum((t.amount_inr for t in transactions if t.settled), Decimal("0.00"))
    total_pending = sum((t.amount_inr for t in transactions if not t.settled), Decimal("0.00"))

    lines = ["=== Day 3: Financial I/O & Data Types ==="]
    for txn in transactions:
        status = "SETTLED" if txn.settled else "PENDING"
        lines.append(
            f"{txn.txn_id:<10} | Acct={txn.account_code:<8} | "
            f"Amount=INR {txn.amount_inr:>10} | Status={status:<7} | Retries={txn.retry_count}"
        )
    sample = transactions[0]
    lines.append(
        f"Types -> txn_id:{type(sample.txn_id).__name__}, "
        f"amount_inr:{type(sample.amount_inr).__name__}, "
        f"settled:{type(sample.settled).__name__}, "
        f"retry_count:{type(sample.retry_count).__name__}"
    )
    lines.append(f"Totals -> Settled: INR {total_settled} | Pending: INR {total_pending}")
    return "\n".join(lines)


def main() -> None:
    """Run Day 3 transaction parsing and formatted output demo."""
    raw_lines = [
        "txn-9001 | gs-eq-01 | 12500.456 | settled | 0",
        "txn-9002 | gs-fx-02 | 8450.10  | pending | 2",
        "txn-9003 | gs-eq-01 | 3100.00  | settled | 1",
    ]
    parsed = [parse_transaction_line(line) for line in raw_lines]
    print(format_ledger_summary(parsed))


if __name__ == "__main__":
    main()
