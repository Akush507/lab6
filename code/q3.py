class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_account_details(self):
        print(f"Account Number: {self.__account_number}, Balance: {self.__balance}")

a = BankAccount("12345", 1000)
a.deposit(500)
a.withdraw(300)
a.get_account_details()
