# Store the user's age and license status
age = 20
has_license = True

# Outer if: Check if the person is 18 older
if age >= 18:
    print("Age requirement met.")

    #Inner if: Runs only if the outer condition is True
    if has_license:
        print("You can drive a car.")
    else:
        print("You need a driving license first.")
else:
    # Runs only if the outer condition is False
    print("You are under 18. You cannot drive.")

# Nested If Example 1- ATM Withdrawal
# Store the user's balance
balance = 5000

# Take the user's pin
pin = int(input("Enter your pin: "))

# outer if: check if the PIN is correct
if pin == 1234:
    print("Your PIN is correct.")
    amount = int(input("Enter your withdraw amount: "))
    # Inner if: Check if balance is suffisient
    if amount <= balance:
        print("Withdrawal successful!")
    else:
        print("Insufficient balance.")

else:
    print("Incorrct PIN.")

# Nested If Example 2- ATM Withdrawal
print("--- Welcome to the ATM ---")

# Variables
correct_pin = "1234"
account_balance = 5000
withdraw_amount = 2000

# Take the user's PIN
entered_pin = input("Please enter your 4-digit PIN: ")

# First Shart: Check if the user's PIN
if entered_pin == correct_pin:
    print("PIN verified seccessfully.")
    if withdraw_amount <= account_balance:
        print(f"Please collect your cash: ${withdraw_amount}")
        print("Transaction successful.")
    else:
        print("Error: Insufficient balance! You cannot withdraw this aount.")

else:
    print("Error: Incorrect PIN! Access Denied.")

# Nested If Example: System Check
system_running = True
password_correct = False

# Outer If: First condition
if system_running == True:
    print("System is ON.")

    # Inner If: Second condition
    if password_correct == True:
        print("Welcome to Dashboard.")
    else:
        print("Incorrect Password!")

else:
    print("System is OFF.")

# Nested If Example: Movie Ticket
age = 15
has_parant = True

# Outer If: Check age First
if age < 18:
    print("You are a minor.")

    # Inner If: Check for parant
    if has_parant == True:
        print("You can watch the movie with a parant.")
    else:
        print("You cannot watch the movie alone.")

else:
    print("You are an adult. You can watch the movie alone.")

# Nested If Example: Game Installed and Internet Working
game_installed = True
internet_working = True

#Outer If: Check the Game Installed to True
if game_installed == True:
    print("Game is installed")

    # Inner If: Check the Internet Working to True
    if not internet_working:
        print("Playing Online Game.")
    else:
        print("Playing Offline Game.") 

else:
    print("Please install the game first.")

# Nested If Example: Store the user's age and has_id status
age = 25
has_id = True

# Outer If: Check the age to True
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Show your ID")

else:
    print("Too young")

# Nested If with Operators
age = 25
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")

day = "Sat"
if day == "Sat" or day == "Sun":
    print("Weekend")

if not has_id:
    print("No ID")
