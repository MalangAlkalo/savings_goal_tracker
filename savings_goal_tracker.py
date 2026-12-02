"""
Purpose:
This program simulates personal banking and emergency savings goal tracker. It allow a user to conduct deposits and/or withdrawals,
manage their acount balances, monitor their savings goals, and view their entire transactions and savings report.  
"""
# Function defination: get_valid_amount() Ask user and validate a positive money amount - return valid float
def get_valid_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount > 0:
                return amount
            else:
                print("Amount must be greater than zero. Try again.")
        except ValueError:
            print("Invalid amount. Please enter a number.")

# Function Defination: deposit() adds money to current balance - return updated balance
def deposit_money(balance, amount):
    balance = balance + amount
    return balance

# Function Defination: withdraw() Subtract only if sufficient funds exist - return updated or unchanged balance
def withdraw_money(balance, amount):
    balance = balance - amount
    return balance
# Function Defination: check_savings_progress() compute progress in percent, subtract balance from savings goal, and return both
def check_savings_progress(balance, goal):
    savings_percentage = (balance / goal) * 100
    remaining_goal = goal - balance
    if remaining_goal < 0:
        remaining_goal = 0
    return savings_percentage, remaining_goal
# Function Defination: display_history() diplay transactions history by appending all transactions in tuples within a list in main.
def display_history(transactions):
    pass
# Function Defination - this functions display the menu options
def display_menu():
    print("----------MAIN MENU---------\n")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Check Savings Progress")
    print("5. View Transaction History")
    print("6. Exit\n")
    print("----------------------------")

# Function Definition: Main() Control the program and coordinate the other functions.

def main():
    balance = 0
    transaction = []
    print("Welcome to your personal savings goal tracker!\n")
    while True:
        try:
            savings_goal = float(input("Enter your Savings Goal: "))
            if savings_goal > 0:
                print(f"Starting Balance: ${balance:.2f}")
                print(f"Savings Goal: ${savings_goal:.2f}\n")
                break 
            else:
                print("Amount must be greater than zero. Try again.")
        except ValueError:
            print("Invalid entry. Please enter a number.")
    
    
    while True:
        display_menu()
        print()
        choice = input("Choose an option (1-6): ")
        if choice == "1":
            amount = get_valid_amount("Enter deposit amount: ")
            balance = deposit_money(balance, amount)
            print("Deposit Successful!")
            print(f"New Balance: ${balance:.2f}")
        elif choice == "2":
            amount = get_valid_amount("Enter withdraw amount: ")
            if balance >= amount:
                balance = withdraw_money(balance, amount)
                print("Withdrawal Successful!")
                print(f"New Balance: ${balance:.2f}")
            else:
                print("Insufficient Balance!")
        elif choice == "3":
            print(f"Your Current Balance is: ${balance:.2f}")
        elif choice == "4":
            savings_percentage, remaining_goal = check_savings_progress(balance, savings_goal)
            print("------Savings Report-----")
            print(f"Current Balance: ${balance}")
            print(f"Savings Goal: ${savings_goal}")
            print(f"Amount Remaining: ${remaining_goal}")
            print(f"Progress: {savings_percentage}%")
            if savings_percentage >= 100:
                print("Congratulations! You have done it!")
            elif savings_percentage > 50:
                print("You are almost at the finish line.Keep going.")
            else:
                print("You are right track towards yours savings goal.")
        elif choice == "5":
            pass
        elif choice == "6":
            break
        else:
            print("Invalid option. Please choose option (1-6).")
    print("Thank you for using Savings Goal Tracker!")
                
main()   
    
    
    
    
    
    
    
    
    
    
    
    
    
    