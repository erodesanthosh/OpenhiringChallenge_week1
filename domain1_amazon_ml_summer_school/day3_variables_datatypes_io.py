"""Day 3: Variables, data types, and structured I/O exercises for ML data prep."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SampleProductRecord:
    """Typed representation of a catalog item for ML preprocessing."""

    product_id: str
    category: str
    price_inr: float
    rating: float
    review_count: int
    in_stock: bool


def parse_product_record(
    raw_id: str,
    raw_category: str,
    raw_price: str,
    raw_rating: str,
    raw_reviews: str,
    raw_stock: str,
) -> SampleProductRecord:
    """Parse raw string inputs into strongly typed Python fields with validation."""
    product_id = raw_id.strip().upper()
    category = raw_category.strip().title()
    if not product_id or not category:
        raise ValueError("product_id and category must be non-empty")

    price_inr = float(raw_price.strip())
    rating = float(raw_rating.strip())
    review_count = int(raw_reviews.strip())
    if price_inr < 0:
        raise ValueError("price_inr cannot be negative")
    if not (0.0 <= rating <= 5.0):
        raise ValueError("rating must be between 0.0 and 5.0")
    if review_count < 0:
        raise ValueError("review_count cannot be negative")

    stock_norm = raw_stock.strip().lower()
    if stock_norm in {"true", "1", "yes", "y"}:
        in_stock = True
    elif stock_norm in {"false", "0", "no", "n"}:
        in_stock = False
    else:
        raise ValueError(f"Unrecognized boolean value for stock: {raw_stock!r}")

    return SampleProductRecord(
        product_id=product_id,
        category=category,
        price_inr=price_inr,
        rating=rating,
        review_count=review_count,
        in_stock=in_stock,
    )


def summarize_types_and_metrics(records: list[SampleProductRecord]) -> dict[str, object]:
    """Compute basic descriptive metrics and confirm field types."""
    if not records:
        raise ValueError("records list cannot be empty")

    avg_price = sum(r.price_inr for r in records) / len(records)
    avg_rating = sum(r.rating for r in records) / len(records)
    total_reviews = sum(r.review_count for r in records)
    in_stock_count = sum(1 for r in records if r.in_stock)

    sample = records[0]
    field_types = {
        "product_id": type(sample.product_id).__name__,
        "category": type(sample.category).__name__,
        "price_inr": type(sample.price_inr).__name__,
        "rating": type(sample.rating).__name__,
        "review_count": type(sample.review_count).__name__,
        "in_stock": type(sample.in_stock).__name__,
    }

    return {
        "count": len(records),
        "avg_price_inr": round(avg_price, 2),
        "avg_rating": round(avg_rating, 2),
        "total_reviews": total_reviews,
        "in_stock_count": in_stock_count,
        "field_types": field_types,
    }


def main() -> None:
    """Demonstrate typed parsing and formatted I/O output."""
    raw_inputs = [
        ("amz-101", "electronics", "2499.50", "4.4", "1280", "yes"),
        ("amz-102", "books", "499.00", "4.8", "640", "true"),
        ("amz-103", "home & kitchen", "1299.00", "4.1", "215", "no"),
    ]
    parsed = [parse_product_record(*row) for row in raw_inputs]
    summary = summarize_types_and_metrics(parsed)

    print("=== Day 3: Variables, Data Types & I/O ===")
    for item in parsed:
        print(
            f"[{item.product_id}] Category={item.category:<14} | "
            f"Price=INR {item.price_inr:>7.2f} | Rating={item.rating:.1f} | "
            f"Reviews={item.review_count:>4} | InStock={item.in_stock}"
        )
    print("\nVerified Field Types:", summary["field_types"])
    print(
        f"Summary -> Items={summary['count']}, Avg Price=INR {summary['avg_price_inr']}, "
        f"Avg Rating={summary['avg_rating']}, Total Reviews={summary['total_reviews']}, "
        f"In Stock={summary['in_stock_count']}"
    )


if __name__ == "__main__":
    main()
