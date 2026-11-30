# Chapter 7: Functions and ATM Simulation

# 1. Function to check current balance
def check_balance(current_balance):
    print(f"\nYour current balance in : ${current_balance:.2f}")

#1. function to deposit money
def deposit(current_balance):
    amount = float(input("Enter amount to deposit: $"))
    if amount > 0:
        new_balance = current_balance + amount
        print(f"Successfully deposited ${amount:.2f}")
        return new_balance
    else:
        print("Invalid amount. Deposit failed.")
        return current_balance

# 3. Function to withdraw moeny
def withdraw(current_balance):
    amount = float(input("Enter amount to withdraw: $"))
    if amount > 0 and amount <= current_balance:
        new_balance = current_balance - amount
        print(f"Successfully withdraw ${amount:.2f}")
        return new_balance
    elif amount > current_balance:
        print("Error: Insufficient funds.")
        return current_balance
    else:
        print("Invalid amount. Withdrawal failed.")
        return current_balance

# --- Main Program Start Here ---
print("=====================================")
print("    Welcome To Python ATM Machine    ")
print("=====================================")

# Starting balance
balance = 1000.0

# Main loop
while True:
    print("\n--- MIAN MANU ---")
    print("1. Check balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exite")

    choice = input("Please select an option (1-4): ")

    if choice == '1':
        check_balance(balance)
    elif choice == '2':
        balance = deposit(balance)
    elif choice == '3':
        balance = withdraw(balance)
    elif choice == '4':
        print("Than you for using Python ATM. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 4.")
