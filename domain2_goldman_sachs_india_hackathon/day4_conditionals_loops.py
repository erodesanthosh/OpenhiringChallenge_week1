"""Day 4: Five conditional and loop exercises for software & fintech engineering."""

from __future__ import annotations


def exercise_1_tiered_transaction_fee(amount: float, is_priority: bool = False) -> float:
    """Exercise 1 (Conditionals): Calculate platform transaction fee by volume tier."""
    if amount <= 0:
        raise ValueError("Transaction amount must be positive")
    if amount <= 1000.0:
        rate = 0.015
    elif amount <= 10000.0:
        rate = 0.010
    else:
        rate = 0.005

    fee = amount * rate
    if is_priority:
        fee += 25.0
    return round(fee, 2)


def exercise_2_max_single_trade_profit(prices: list[float]) -> float:
    """Exercise 2 (For Loop): Find maximum profit from one buy followed by one sell."""
    if len(prices) < 2:
        raise ValueError("At least two price points are required")

    min_price = prices[0]
    best_profit = 0.0
    for price in prices[1:]:
        profit = price - min_price
        if profit > best_profit:
            best_profit = profit
        if price < min_price:
            min_price = price
    return round(best_profit, 2)


def exercise_3_binary_search_first_ge(sorted_values: list[int], target: int) -> int:
    """Exercise 3 (While Loop): Return index of first element >= target, or -1 if none."""
    left = 0
    right = len(sorted_values) - 1
    answer = -1
    while left <= right:
        mid = left + (right - left) // 2
        if sorted_values[mid] >= target:
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
    return answer


def exercise_4_validate_balanced_brackets(expr: str) -> bool:
    """Exercise 4 (Loop + Stack): Check whether (), [], {} brackets are properly balanced."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in expr:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def exercise_5_compound_growth_schedule(
    principal: float, annual_rate_pct: float, years: int
) -> list[tuple[int, float]]:
    """Exercise 5 (Loop): Generate year-by-year compounded balance schedule."""
    if principal <= 0 or annual_rate_pct < 0 or years <= 0:
        raise ValueError("principal and years must be positive; annual_rate_pct non-negative")

    balance = principal
    rate = annual_rate_pct / 100.0
    schedule: list[tuple[int, float]] = []
    for year in range(1, years + 1):
        balance *= 1.0 + rate
        schedule.append((year, round(balance, 2)))
    return schedule


def main() -> None:
    """Execute all five Week 1 conditional and loop exercises."""
    print("=== Day 4: Conditional & Loop Exercises (Domain 2) ===")
    print("1. Fee (INR 5000, priority):", exercise_1_tiered_transaction_fee(5000.0, is_priority=True))
    print("2. Max single-trade profit:", exercise_2_max_single_trade_profit([105.0, 98.0, 102.0, 118.0, 112.0]))
    print("3. First index >= 45:", exercise_3_binary_search_first_ge([10, 22, 35, 45, 60, 75], 45))
    print("4. Brackets '{[()]}' valid:", exercise_4_validate_balanced_brackets("{[()]}"))
    print("5. 3-year growth (10000 @ 8%):", exercise_5_compound_growth_schedule(10000.0, 8.0, 3))


if __name__ == "__main__":
    main()
