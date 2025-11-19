import json
import os
from Employee import Employee

class AuthManager:
    FILE = "employees.json"

    def __init__(self):
        if not os.path.exists(self.FILE):
            with open(self.FILE, "w") as f:
                json.dump([], f)

    def register(self, username, password):
        employees = self._load()

        for emp in employees:
            if emp["username"] == username:
                print("User already exists.")
                return False

        employees.append({"username": username, "password": password})
        self._save(employees)
        print("Registration successful.")
        return True

    def login(self, username, password):
        employees = self._load()

        for emp in employees:
            if emp["username"] == username and emp["password"] == password:
                print("Login successful.")
                return Employee(username, password)

        print("Invalid username or password.")
        return None

    def _load(self):
        with open(self.FILE, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.FILE, "w") as f:
            json.dump(data, f, indent=4)
