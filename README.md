# Save the Penny - Personal Expense Tracker

Track your monthly pocket money and keep **Piggy**, a virtual pet, happy. Piggy's mood changes with the
share of your budget you have spent. Expenses are saved to a CSV file and loaded again on the next run
(one CSV file = one month).

## Run
```bash
pip install -r requirements.txt
python main.py                 # uses expenses.csv
python main.py other.csv       # use a different month's file
python test_piggy.py           # run the tests
```

## Files
| File | Purpose |
|---|---|
| `main.py` | Menu (`while` + `if/elif/else`), prompts, input validation |
| `tracker.py` | `ExpenseTracker` class: totals, money left, mood, badges, category totals (pandas) |
| `piggy_utils.py` | User-defined module: categories tuple, validation, CSV load/save (pandas), pie chart (matplotlib) |
| `test_piggy.py` | Tests for mood boundaries, badges, validation and CSV handling |
| `expenses.csv` | Saved expenses from a real run (10 expenses, budget 3000) |
| `charts/spending_pie.png` | Pie chart produced by menu option 6 |
| `screenshots/` | Screenshots of the menu, outputs and pie chart |

## Game rules
| Budget used | Mood | Message |
|---|---|---|
| Below 50% | Happy | Great going! |
| 50% to below 80% | Okay | Keep an eye on it. |
| 80% to 100% | Worried | Slow down! |
| Above 100% | Broke | Piggy is empty! |

| Badge | How to earn it |
|---|---|
| First Step | Add your first expense |
| Record Keeper | Add 10 expenses |
| Smart Saver | 10 or more expenses and less than 80% of the budget used |

Categories (a tuple): Food, Travel, Study, Fun, Other. The budget and every amount must be more than zero.
Today's date is saved automatically with each expense.

## Error handling
Wrong budget or amount (text, zero, negative) and wrong category (e.g. `Gym`) ask again; category matching ignores case.
A missing CSV starts a fresh month; bad CSV rows are skipped with a message; invalid menu choices are rejected;
save errors are reported without crashing.

## Screenshots
**Budget validation, first expense, summary, mood and badges** (50% used = Okay, boundary included)
![](screenshots/01_budget_first_expense.png)

**Saved CSV is loaded on start; adding more expenses**
![](screenshots/02_load_and_add_expenses.png)

**Show expenses, summary, mood and all three badges**
![](screenshots/03_expenses_summary_badges.png)

**Pie chart (option 6)**
![](screenshots/04_pie_chart_menu.png)
![](screenshots/05_pie_chart.png)

**Missing file, empty state and wrong inputs**
![](screenshots/06_error_handling.png)

**Tests: all four mood levels and boundaries**
![](screenshots/07_tests_and_mood_levels.png)
