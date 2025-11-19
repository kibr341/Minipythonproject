import uuid

class Expense:
    def __init__(self, amount, description, status="pending", expense_id=None):
        self.expense_id = expense_id if expense_id else str(uuid.uuid4())
        self.amount = amount
        self.description = description
        self.status = status

    def to_dict(self):
        return {
            "expense_id": self.expense_id,
            "amount": self.amount,
            "description": self.description,
            "status": self.status
        }

    @staticmethod
    def from_dict(data):
        return Expense(
            amount=data["amount"],
            description=data["description"],
            status=data["status"],
            expense_id=data["expense_id"]
        )
