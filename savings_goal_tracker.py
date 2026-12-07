"""
Purpose: This program simulates a personal banking and savings goal tracker. It allows a user to conduct deposits and/or withdrawals,
manage their account balances, monitor their savings goals, and view their entire transactions and savings report.
"""
# get_valid_amount() Ask user for a validated amount. It returns the amount in float. 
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

# deposit() adds amount to the current balance - return updated balance
def deposit_money(balance, amount):
    balance = balance + amount
    return balance

# withdraw() Subtract amount from the current balance - return updated or unchanged balance
def withdraw_money(balance, amount):
    balance = balance - amount
    return balance
# check_savings_progress() computes progress in percent, subtracts balance from savings goal, and returns savings percent and remaining goal
def check_savings_progress(balance, goal):
    savings_percentage = (balance/goal) * 100
    remaining_goal = goal - balance
    if remaining_goal < 0:
        remaining_goal = 0
    return savings_percentage, remaining_goal
# display_history() when invoke in the main function displays transaction history by appending all transactions in tuples within a list.
def display_history(transactions):
    if len(transactions) == 0:
        print("No transactions yet.")
    else:
        total_deposits = 0.00
        total_withdrawals = 0.00
        
        for transaction_type, transaction_amount in transactions:
            print(f"{transaction_type}: ${transaction_amount:.2f}")
            if transaction_type == "Deposit":
                total_deposits = total_deposits + transaction_amount
            elif transaction_type == "Withdrawal":
                total_withdrawals = total_withdrawals + transaction_amount
        print(f"Total Deposits: ${total_deposits:.2f}")
        print(f"Total Withdrawals: ${total_withdrawals:.2f}")
# display_menu() displays the menu options for the user to select
def display_menu():
    print()
    print("----------MAIN MENU---------\n")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Check Savings Progress")
    print("5. View Transaction History")
    print("6. Exit\n")
    print("----------------------------")

# Main() controls the entire program and coordinates with other functions.

def main():
    balance = 0
    transactions = []
    print("Welcome to your personal banking and savings goal tracker!\n")
    while True:
        savings_goal = get_valid_amount("Enter your savings Goal: ")
        print(f"Starting Balance: ${balance:.2f}")
        print(f"Savings Goal: ${savings_goal:.2f}\n")
        break
        
    while True:
        display_menu()
        print()
        choice = input("Choose an option (1-6): ")
        print()
        if choice == "1":
            amount = get_valid_amount("Enter deposit amount: ")
            balance = deposit_money(balance, amount)
            transactions.append(("Deposit", amount))
            print("Deposit Successful!")
            print(f"Current Balance: ${balance:.2f}")
        elif choice == "2":
            amount = get_valid_amount("Enter withdraw amount: ")
            if balance >= amount:
                balance = withdraw_money(balance, amount)
                transactions.append(("Withdrawal", amount))
                print("Withdrawal Successful!")
                print(f"Current Balance: ${balance:.2f}")
            else:
                print("Insufficient Balance!")
        elif choice == "3":
            print(f"Your Current Balance is: ${balance:.2f}")
        elif choice == "4":
            savings_percentage, remaining_goal = check_savings_progress(balance, savings_goal)
            print("------Savings Report-----\n\n")
            print(f"Current Balance: ${balance:.2f}")
            print(f"Savings Goal: ${savings_goal:.2f}")
            print(f"Amount Remaining: ${remaining_goal:.2f}")
            print(f"Progress: {savings_percentage:.2f}%")
            print()
            if savings_percentage >= 100:
                print("Congratulations! Savings goal achieved!")
            elif savings_percentage > 50:
                print("Keep going. You're getting closer to your savings goal.")
            else:
                print("Keep saving towards your goal!")
        elif choice == "5":
            print("------Transaction History-----\n\n")
            display_history(transactions)
            print(f"Current Balance: ${balance:.2f}\n")
        elif choice == "6":
            break
        else:
            print("Invalid option. Please choose option (1-6).")
    print("Thank you for using Personal Banking and Savings Goal Tracker.")
                
main()  