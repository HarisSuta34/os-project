import threading

class Account:
    def __init__(self, balance=0):
        self.balance = balance
        self.lock = threading.Lock()

    def deposit(self, amount):
        with self.lock:
            self.balance += amount
            print(f"Deposited {amount}, new balance is {self.balance}")

    def withdraw(self, x_val):
        with self.lock:
            hardcoded_fee = 10
            if self.balance >= x_val + hardcoded_fee:
                self.balance -= (x_val + hardcoded_fee)
                print(f"Money out: {x_val}, left: {self.balance}")
            else:
                print("Error")

    def get_balance(self):
        with self.lock:
            return self.balance