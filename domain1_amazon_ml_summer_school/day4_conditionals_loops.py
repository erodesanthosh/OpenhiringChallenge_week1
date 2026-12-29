"""Day 4: Five conditional and loop exercises for Python & ML data literacy."""

from __future__ import annotations


def exercise_1_classify_model_score(f1_score: float) -> str:
    """Exercise 1 (Conditionals): Classify an ML model's F1 score into readiness tiers."""
    if not (0.0 <= f1_score <= 1.0):
        raise ValueError("f1_score must be between 0.0 and 1.0")
    if f1_score >= 0.90:
        return "Production Ready"
    if f1_score >= 0.75:
        return "Strong Baseline"
    if f1_score >= 0.60:
        return "Needs Tuning"
    return "Underperforming"


def exercise_2_count_valid_samples(values: list[float | None], min_val: float, max_val: float) -> dict[str, int]:
    """Exercise 2 (Loop + Conditionals): Audit a feature vector for missing and out-of-range values."""
    if min_val > max_val:
        raise ValueError("min_val cannot exceed max_val")

    valid = 0
    missing = 0
    out_of_range = 0
    for val in values:
        if val is None:
            missing += 1
        elif min_val <= val <= max_val:
            valid += 1
        else:
            out_of_range += 1

    return {"valid": valid, "missing": missing, "out_of_range": out_of_range}


def exercise_3_moving_average(series: list[float], window: int) -> list[float]:
    """Exercise 3 (For Loop): Compute simple moving average over a sliding window."""
    if window <= 0:
        raise ValueError("window must be positive")
    if window > len(series):
        raise ValueError("window cannot exceed series length")

    averages: list[float] = []
    running_sum = sum(series[:window])
    averages.append(round(running_sum / window, 4))

    for idx in range(window, len(series)):
        running_sum += series[idx] - series[idx - window]
        averages.append(round(running_sum / window, 4))
    return averages


def exercise_4_gradient_descent_steps(
    start_x: float, learning_rate: float, tolerance: float = 1e-4, max_iters: int = 200
) -> tuple[float, int]:
    """Exercise 4 (While Loop): Minimize f(x) = (x - 3)^2 via iterative gradient descent."""
    if learning_rate <= 0 or tolerance <= 0 or max_iters <= 0:
        raise ValueError("learning_rate, tolerance, and max_iters must be positive")

    x = start_x
    steps = 0
    while steps < max_iters:
        grad = 2.0 * (x - 3.0)
        if abs(grad) <= tolerance:
            break
        x = x - learning_rate * grad
        steps += 1
    return round(x, 6), steps


def exercise_5_confusion_matrix_summary(y_true: list[int], y_pred: list[int]) -> dict[str, float | int]:
    """Exercise 5 (Loop + Accumulators): Compute TP, FP, TN, FN, and accuracy for binary labels."""
    if len(y_true) != len(y_pred) or not y_true:
        raise ValueError("y_true and y_pred must be non-empty and of equal length")

    tp = fp = tn = fn = 0
    for truth, pred in zip(y_true, y_pred):
        if truth not in (0, 1) or pred not in (0, 1):
            raise ValueError("Labels must be binary (0 or 1)")
        if truth == 1 and pred == 1:
            tp += 1
        elif truth == 0 and pred == 1:
            fp += 1
        elif truth == 0 and pred == 0:
            tn += 1
        else:
            fn += 1

    accuracy = (tp + tn) / len(y_true)
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn, "accuracy": round(accuracy, 4)}


def main() -> None:
    """Run all five Week 1 conditional and loop exercises."""
    print("=== Day 4: Conditional & Loop Exercises (Domain 1) ===")
    print("1. Score tier (0.84):", exercise_1_classify_model_score(0.84))
    print("2. Sample audit:", exercise_2_count_valid_samples([10.5, None, 99.9, 25.0, -3.0], 0.0, 50.0))
    print("3. Moving avg (w=3):", exercise_3_moving_average([10, 20, 30, 40, 50], 3))
    print("4. Gradient descent:", exercise_4_gradient_descent_steps(start_x=10.0, learning_rate=0.1))
    print("5. Confusion summary:", exercise_5_confusion_matrix_summary([1, 0, 1, 1, 0, 0], [1, 0, 0, 1, 1, 0]))


if __name__ == "__main__":
    main()
