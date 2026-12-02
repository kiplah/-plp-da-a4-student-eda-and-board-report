"""Dataset generators for Engagement 1 (Student Performance) and Engagement 2 (Duka Electronics)."""

import numpy as np
import pandas as pd


def generate_student_performance():
    """Generate 1,200 student records (seed 55) -> student_performance.csv."""
    rng = np.random.default_rng(55)
    n = 1200

    counties = rng.choice(["Nairobi", "Kiambu", "Nakuru", "Kisumu", "Mombasa"], size=n, p=[0.25, 0.20, 0.20, 0.18, 0.17])
    school_type = rng.choice(["Public", "Private"], size=n, p=[0.68, 0.32])
    gender = rng.choice(["Female", "Male"], size=n, p=[0.51, 0.49])

    study_hours = np.clip(rng.normal(12, 4.5, size=n), 1, 35).round(1)
    # Inject a few realistic high-study outliers
    outlier_idx = rng.choice(n, size=10, replace=False)
    study_hours[outlier_idx] = rng.uniform(28, 36, size=10).round(1)

    attendance_pct = np.clip(rng.normal(82, 10, size=n), 45, 100).round(1)

    school_bonus = np.where(school_type == "Private", 8.0, 0.0)
    base = 42 + 1.1 * study_hours + 0.18 * attendance_pct + school_bonus

    math_score = np.clip(base + rng.normal(0, 8, size=n), 15, 100).round(1)
    english_score = np.clip(base + rng.normal(2, 7.5, size=n), 15, 100).round(1)
    science_score = np.clip(base + rng.normal(-1, 8.5, size=n), 15, 100).round(1)

    df = pd.DataFrame({
        "student_id": [f"STU{i:04d}" for i in range(1, n + 1)],
        "county": counties,
        "school_type": school_type,
        "gender": gender,
        "study_hours": study_hours,
        "attendance_pct": attendance_pct,
        "math_score": math_score,
        "english_score": english_score,
        "science_score": science_score,
    })
    df.to_csv("student_performance.csv", index=False)


def generate_duka_sales():
    """Generate 1,000 Duka Electronics orders (Jan-Jun 2026, seed 2026) -> duka_sales.csv."""
    rng = np.random.default_rng(2026)
    n = 1000

    branches = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"]
    channels = ["In-Store", "Online"]
    products = {
        "Smartphone": 32000,
        "Laptop": 65000,
        "Headphones": 4500,
        "Smartwatch": 18000,
        "Bluetooth Speaker": 8500,
        "Tablet": 29000,
        "Power Bank": 3200,
        "USB-C Cable": 1200,
    }
    product_names = list(products.keys())

    chosen_products = rng.choice(product_names, size=n, p=[0.18, 0.10, 0.16, 0.12, 0.14, 0.10, 0.12, 0.08])
    unit_prices = np.array([products[p] for p in chosen_products])
    quantities = rng.integers(1, 5, size=n)

    order_dates = (
        pd.to_datetime("2026-01-01")
        + pd.to_timedelta(rng.integers(0, 181, size=n), unit="D")
    ).strftime("%Y-%m-%d")

    duka_df = pd.DataFrame({
        "order_id": [f"ORD{i:04d}" for i in range(1, n + 1)],
        "order_date": order_dates,
        "branch": rng.choice(branches, size=n, p=[0.32, 0.22, 0.18, 0.16, 0.12]),
        "channel": rng.choice(channels, size=n, p=[0.58, 0.42]),
        "product": chosen_products,
        "unit_price": unit_prices,
        "quantity": quantities,
    })
    duka_df.to_csv("duka_sales.csv", index=False)


if __name__ == "__main__":
    generate_student_performance()
    generate_duka_sales()
    print("Generated student_performance.csv and duka_sales.csv.")
