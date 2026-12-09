"""User-defined module: validation, CSV storage and the pie chart."""
import math
import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")
CSV_COLUMNS = ["date", "amount", "category", "note"]


def fmt(number):
    """60.0 -> '60', 12.5 -> '12.5', 12.345 -> '12.35'."""
    return f"{number:.2f}".rstrip("0").rstrip(".")


def parse_amount(text):
    """Convert text to a positive amount (2 decimals). Raises ValueError."""
    try:
        value = float(str(text).strip())
    except ValueError:
        raise ValueError("Please enter a number, for example 250.")
    value = round(value, 2)
    if not math.isfinite(value) or value <= 0:
        raise ValueError("The amount must be greater than zero.")
    return value


def parse_category(text):
    """Match a category ignoring case; returns the proper spelling."""
    wanted = str(text).strip().casefold()
    for category in CATEGORIES:
        if category.casefold() == wanted:
            return category
    raise ValueError("Category must be one of: " + ", ".join(CATEGORIES) + ".")


def load_expenses(path):
    """Read expenses from a CSV file.

    Returns (list_of_expense_dicts, number_of_bad_rows_skipped).
    Raises FileNotFoundError if the file is missing, ValueError if it is unusable.
    """
    try:
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
    except pd.errors.EmptyDataError:
        return [], 0
    if not set(CSV_COLUMNS).issubset(df.columns):
        raise ValueError("CSV must have the columns: " + ", ".join(CSV_COLUMNS))
    expenses, skipped = [], 0
    for row in df.to_dict("records"):
        try:
            datetime.strptime(row["date"], "%Y-%m-%d")
            expenses.append({"date": row["date"],
                             "amount": parse_amount(row["amount"]),
                             "category": parse_category(row["category"]),
                             "note": row["note"]})
        except ValueError:
            skipped += 1
    return expenses, skipped


def save_expenses(path, expenses):
    """Write the expenses list to a CSV file (whole month in one file)."""
    df = pd.DataFrame(expenses, columns=CSV_COLUMNS)
    df["amount"] = [int(a) if float(a).is_integer() else a for a in df["amount"]]
    df.to_csv(path, index=False)


def draw_pie_chart(totals, grand_total, path="charts/spending_pie.png", show=True):
    """Pie chart of spending per category. totals: {category: amount}."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    labels = [c for c in CATEGORIES if totals.get(c, 0) > 0]
    values = [totals[c] for c in labels]
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90,
           colors=["#f4a261", "#2a9d8f", "#457b9d", "#e76f51", "#adb5bd"][:len(labels)])
    ax.set_title(f"Spending by Category (Total: {fmt(grand_total)})")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    if show:
        plt.show()
    plt.close(fig)
    return path
