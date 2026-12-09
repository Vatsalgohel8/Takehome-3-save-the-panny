"""The ExpenseTracker class: expenses, totals, Piggy's mood and badges."""
from datetime import date

import pandas as pd


class ExpenseTracker:
    def __init__(self, budget, expenses=None):
        self.budget = budget
        self.expenses = list(expenses) if expenses else []   # list of dicts

    def add_expense(self, amount, category, note):
        expense = {"date": date.today().isoformat(),          # saved automatically
                   "amount": amount, "category": category, "note": note}
        self.expenses.append(expense)
        return expense

    def total_spent(self):
        return round(sum(e["amount"] for e in self.expenses), 2)

    def money_left(self):
        return round(self.budget - self.total_spent(), 2)

    def percent_used(self):
        return self.total_spent() * 100 / self.budget

    def mood(self):
        """Return (mood, message, face) from the share of budget used."""
        used = self.percent_used()
        if used < 50:
            return "Happy", "Great going!", "(^o^)"
        if used < 80:
            return "Okay", "Keep an eye on it.", "(-_-)"
        if used <= 100:
            return "Worried", "Slow down!", "(;o;)"
        return "Broke", "Piggy is empty!", "(x_x)"

    def badges(self):
        count, earned = len(self.expenses), []
        if count >= 1:
            earned.append("First Step")
        if count >= 10:
            earned.append("Record Keeper")
        if count >= 10 and self.percent_used() < 80:
            earned.append("Smart Saver")
        return earned

    def category_totals(self):
        """Total spent per category, using pandas."""
        if not self.expenses:
            return {}
        df = pd.DataFrame(self.expenses)
        return df.groupby("category")["amount"].sum().round(2).to_dict()
