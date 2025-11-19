from auth_manager import AuthManager
from expensesManager import ExpenseManager
from expense import Expense

class EmployeeApp:

    def __init__(self):
        self.auth = AuthManager()
        self.expenses = ExpenseManager()
        self.current_user = None

    def run(self):
        while True:

            print("1. Register")
            print("2. Login")
            print("3. Exit")

            choice = input("Choose: ")

            if choice == "1":
                self.register()
            elif choice == "2":
                self.login()
            elif choice == "3":
                break
            else:
                print("Invalid choice.")

    def register(self):
        u = input("Username: ")
        p = input("Password: ")
        self.auth.register(u, p)

    def login(self):
        u = input("Username: ")
        p = input("Password: ")
        user = self.auth.login(u, p)
        if user:
            self.current_user = user
            self.menu()

    def menu(self):
        while True:

            print("1. Submit new expense")
            print("2. View all expenses")
            print("3. Edit pending expense")
            print("4. Delete pending expense")
            print("5. View approved/denied history")
            print("6. Logout")

            choice = input("Choose: ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.edit_expense()
            elif choice == "4":
                self.delete_expense()
            elif choice == "5":
                self.view_history()
            elif choice == "6":
                break
            else:
                print("Invalid choice.")

    def add_expense(self):
        amount = float(input("Amount: "))
        desc = input("Description: ")
        exp = Expense(amount, desc)
        self.expenses.add_expense(self.current_user.username, exp)

    def view_expenses(self):
        items = self.expenses.view_expenses(self.current_user.username)

        for e in items:
            print(f"{e.expense_id} | {e.amount} | {e.description} | {e.status}")

    def edit_expense(self):
        exp_id = input("Enter expense ID to edit: ")
        amount = float(input("New amount: "))
        desc = input("New description: ")
        self.expenses.edit_expense(self.current_user.username, exp_id, amount, desc)

    def delete_expense(self):
        exp_id = input("Enter expense ID to delete: ")
        self.expenses.delete_expense(self.current_user.username, exp_id)

    def view_history(self):
        items = self.expenses.view_expenses(self.current_user.username)
        print("\n--- Expense History (Approved/Denied) ---")
        for e in items:
            if e.status in ("approved", "denied"):
                print(f"{e.expense_id} | {e.amount} | {e.description} | {e.status}")


if __name__ == "__main__":
    EmployeeApp().run()
