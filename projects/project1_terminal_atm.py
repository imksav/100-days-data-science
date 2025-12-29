# Terminal ATM

import os

is_logged_in = False
balance = 1000
statement = []

# functions

def login():
     global is_logged_in
     for i in range(3):
          pin = input("Enter your 4-digit PIN: ")
          if pin == "1010":
               is_logged_in = True
               print("Access Granted. Welcome!")
               break
          else:
               print("Incorrect PIN. Try again. Attempts Left:", 3-i-1)
          if i == 2:
               print("Access Denied. Please contact your bank.")
     return False
     
def check_balance(balance):
     print("Your current balance is: £", balance)
     
def deposit(balance, amount):
     if amount <= 0:
          print("Invalid amount. Transaction cancelled.")
          return balance
     else:
          balance += amount
          print("£", amount, "deposited successfully.")
          statement.append(("Deposit", amount))
          print("New balance is: £", balance)
          return balance

def withdraw(balance, amount):
     if amount > balance:
          print("Insufficient funds. Transaction cancelled.")
          return balance
     elif amount <= 0:
          print("Invalid amount. Transaction cancelled.")
          return balance
     else:
          balance -= amount
          print("£", amount, "withdrawn successfully.")
          statement.append(("Withdraw", amount))
          print("New balance is: £", balance)
          return balance

def check_statement():
     if not statement:
          print("No transactions yet.")
     else:
          print("Transaction Statement:")
          for trans in statement:
               print(trans[0], ": £", trans[1])
               
# Main Program
print("Welcome to the Terminal ATM")
login()

while is_logged_in:
     print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. View Statement\n5. Clear\n6. Logout")
     choice = input("Choose an option (1-6): ")
     if choice == '1':
          check_balance(balance)
     elif choice == '2':
          deposit_amount = float(input("Enter amount to deposit: £"))
          balance = deposit(balance, deposit_amount)
     elif choice == '3':
          withdraw_amount = float(input("Enter amount to withdraw: £"))
          balance = withdraw(balance, withdraw_amount)
     elif choice == '4':
          check_statement()
     elif choice == '5':
          os.system('cls' if os.name == 'nt' else 'clear')
     elif choice == '6':
          is_logged_in = False
          print("You have been logged out. Thank you for using our ATM.")