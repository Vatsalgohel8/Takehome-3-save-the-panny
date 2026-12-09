"""Save the Penny - expense tracker with a virtual pet.  Usage: python main.py [file.csv]"""
import sys

import piggy_utils as pu
from tracker import ExpenseTracker

MENU = """
===== SAVE THE PIGGY =====
1. Add expense
2. Show expenses
3. Summary
4. Piggy's mood
5. My badges
6. Pie chart
0. Save and exit"""

BADGE_HINTS = {"First Step": "add your first expense",
               "Record Keeper": "add 10 expenses",
               "Smart Saver": "10+ expenses and under 80% of budget used"}


def ask_budget():
    while True:
        try:
            return pu.parse_amount(input("Enter monthly budget:\n>> "))
        except ValueError as err:
            print(err)


def ask_new_expense():
    while True:
        try:
            amount = pu.parse_amount(input("Enter amount:\n>> "))
            break
        except ValueError as err:
            print(err)
    while True:
        try:
            category = pu.parse_category(input("Enter category:\n>> "))
            break
        except ValueError as err:
            print(err)
    note = input("Enter note:\n>> ").strip()
    return amount, category, note


def show_expenses(tracker):
    if not tracker.expenses:
        print("No expenses yet.")
        return
    print(f"{'#':>3}  {'Date':<11}{'Category':<10}{'Amount':>9}  Note")
    for i, e in enumerate(tracker.expenses, 1):
        print(f"{i:>3}  {e['date']:<11}{e['category']:<10}{pu.fmt(e['amount']):>9}  {e['note']}")


def show_summary(tracker):
    left = tracker.money_left()
    print(f"Total spent : {pu.fmt(tracker.total_spent())}")
    print(f"Money left : {pu.fmt(left)}" + (" (over budget!)" if left < 0 else ""))
    print(f"Budget used : {pu.fmt(tracker.percent_used())}%")


def show_mood(tracker):
    mood, message, face = tracker.mood()
    print(f"  {face}")
    print(f"Piggy is {mood}: {message}")


def show_badges(tracker):
    earned = tracker.badges()
    print("Badges: " + (", ".join(earned) if earned else "none yet"))
    for name, hint in BADGE_HINTS.items():
        if name not in earned:
            print(f"  Locked - {name}: {hint}")


def save(tracker, path):
    try:
        pu.save_expenses(path, tracker.expenses)
        print(f"Saved {len(tracker.expenses)} expense(s) to {path}")
        return True
    except OSError as err:
        print(f"Could not save the file: {err}")
        return False


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "expenses.csv"
    budget = ask_budget()
    expenses = []
    try:
        expenses, skipped = pu.load_expenses(path)
        print(f"Loaded {len(expenses)} expense(s) from {path}.")
        if skipped:
            print(f"Skipped {skipped} invalid row(s).")
    except FileNotFoundError:
        print(f"No saved file found ({path}). Starting fresh.")
    except (ValueError, OSError) as err:
        print(f"Could not read {path}: {err}. Starting fresh.")
    tracker = ExpenseTracker(budget, expenses)

    try:
        while True:
            print(MENU)
            choice = input("Enter your choice:\n>> ").strip()
            if choice == "1":
                amount, category, note = ask_new_expense()
                tracker.add_expense(amount, category, note)
                print("Expense added.")
            elif choice == "2":
                show_expenses(tracker)
            elif choice == "3":
                show_summary(tracker)
            elif choice == "4":
                show_mood(tracker)
            elif choice == "5":
                show_badges(tracker)
            elif choice == "6":
                if tracker.expenses:
                    print("Pie chart saved to " + pu.draw_pie_chart(
                        tracker.category_totals(), tracker.total_spent()))
                else:
                    print("No expenses yet, so there is nothing to draw.")
            elif choice == "0":
                if save(tracker, path):
                    print("Bye! Keep Piggy happy.")
                    break
            else:
                print("Invalid choice. Please enter a number from 0 to 6.")
    except (EOFError, KeyboardInterrupt):
        print()
        save(tracker, path)


if __name__ == "__main__":
    main()
