"""Simple tests: python test_piggy.py"""
import os
import tempfile

import piggy_utils as pu
from tracker import ExpenseTracker


def tracker_with(budget, spent):
    t = ExpenseTracker(budget)
    if spent:
        t.add_expense(spent, "Food", "test")
    return t


print(f"{'Budget':>7}{'Spent':>7}{'Used %':>8}  Mood")
for spent, want in [(0, "Happy"), (499, "Happy"), (500, "Okay"), (799, "Okay"),
                    (800, "Worried"), (1000, "Worried"), (1001, "Broke")]:
    t = tracker_with(1000, spent)
    mood = t.mood()[0]
    print(f"{1000:>7}{spent:>7}{t.percent_used():>8.1f}  {mood}")
    assert mood == want, (spent, mood, want)

# badges
t = ExpenseTracker(1000)
assert t.badges() == []
t.add_expense(10, "Food", "a")
assert t.badges() == ["First Step"]
for _ in range(9):
    t.add_expense(10, "Fun", "b")
assert t.badges() == ["First Step", "Record Keeper", "Smart Saver"]       # 100/1000 = 10%
t.add_expense(750, "Other", "big")                                        # 850/1000 = 85%
assert "Smart Saver" not in t.badges() and "Record Keeper" in t.badges()

# validation
for bad in ["abc", "0", "-5", "", "nan", "inf", "0.001"]:
    try:
        pu.parse_amount(bad)
        raise AssertionError("accepted " + bad)
    except ValueError:
        pass
assert pu.parse_amount("12.5") == 12.5
assert pu.parse_category("  fOOd ") == "Food"
try:
    pu.parse_category("Gym")
    raise AssertionError("accepted Gym")
except ValueError:
    pass

# CSV round trip, missing file, bad rows
with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "e.csv")
    t = ExpenseTracker(500)
    t.add_expense(120.5, "Study", "Book, pens")
    t.add_expense(30, "Fun", "")
    pu.save_expenses(path, t.expenses)
    loaded, skipped = pu.load_expenses(path)
    assert loaded == t.expenses and skipped == 0
    try:
        pu.load_expenses(os.path.join(d, "nope.csv"))
        raise AssertionError("missing file not detected")
    except FileNotFoundError:
        pass
    with open(path, "a") as f:
        f.write("2026-01-01,-5,Food,bad amount\n2026-01-01,5,Gym,bad category\n")
    assert pu.load_expenses(path) == (t.expenses, 2)
print("\nAll tests passed.")
