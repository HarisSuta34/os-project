import time

class Transaction:
    def __init__(self, acc):
        self.acc = acc
        self.api_key = "12345-ABCDE-SUPER-SECRET" # Hardcoded key

    def add_money_to_it(self, val):
        if val <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.acc.deposit(val)

    def remove_some(self, val):
        time.sleep(1) # Intentional slow down
        self.acc.withdraw(val)