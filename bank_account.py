
class InsufficientFundsError(Exception):
    pass


class BankAccount:
    acc_counter = 100

    def __init__(self, name, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        self.acc = BankAccount.acc_counter
        BankAccount.acc_counter += 1

        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount <= self.__balance:
            self.__balance -= amount
            return self.__balance
        else:
            raise InsufficientFundsError("Not enough funds.")

    def get_balance(self):
        return self.__balance

    def details(self):
        return (
            f"Account Number: {self.acc}\n"
            f"Account Holder: {self.name}\n"
            f"Balance: {self.__balance}"
        )


james = BankAccount("James", 5000)
abdullah = BankAccount("Abdullah", 4000)

print(james.details())
print()
print(abdullah.details())

james.deposit(1000)
abdullah.withdraw(500)

print("\nAfter Transactions:")
print(james.details())
print()
print(abdullah.details())
