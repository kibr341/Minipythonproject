import json
import os
from expense import Expense

class ExpenseManager:
    FOLDER = "expenses"

    def __init__(self):
        if not os.path.exists(self.FOLDER):
            os.makedirs(self.FOLDER)

    def _get_file(self, username):
        return f"{self.FOLDER}/{username}_expenses.json"

    def _load(self, username):
        file_path = self._get_file(username)
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump([], f)
        with open(file_path, "r") as f:
            return json.load(f)

    def _save(self, username, data):
        with open(self._get_file(username), "w") as f:
            json.dump(data, f, indent=4)

    def add_expense(self, username, expense: Expense):
        data = self._load(username)
        data.append(expense.to_dict())
        self._save(username, data)
        print("Expense submitted successfully.")

    def view_expenses(self, username):
        data = self._load(username)
        return [Expense.from_dict(e) for e in data]

    def edit_expense(self, username, expense_id, new_amount, new_description):
        data = self._load(username)
        for e in data:
            if e["expense_id"] == expense_id and e["status"] == "pending":
                e["amount"] = new_amount
                e["description"] = new_description
                self._save(username, data)
                print("Expense updated.")
                return
        print("Cannot edit. Expense not found or not pending.")

    def delete_expense(self, username, expense_id):
        data = self._load(username)
        for e in data:
            if e["expense_id"] == expense_id and e["status"] == "pending":
                data.remove(e)
                self._save(username, data)
                print("Expense deleted.")
                return
        print("Cannot delete. Expense not found or not pending.")
