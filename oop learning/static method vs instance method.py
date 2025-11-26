# class BankAccount:
#     Min_Balance = 0
#
#     def __init__(self, owner, balance = 0):
#         self.owner = owner
#         self.balance = balance
#
#     def deposit(self, amount):
#         if amount > 0:
#             self.balance +=amount
#             print(f"{self.owner}'s new balance {self.balance}")
#         else:
#             print("The deposit must be greater than zero")
#
#     @staticmethod
#     def valid_interest_rate(rate):
#         return 0<= rate <=5
#
# account = BankAccount("hemanth", 1500)
# account.deposit(500)
# print(BankAccount.valid_interest_rate(3))
# print(BankAccount.valid_interest_rate(10))
from os.path import split


