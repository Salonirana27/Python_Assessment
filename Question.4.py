# Python Program for Menu-Driven Banking Application

# Initial balance
balance = 0

# Infinite loop
while True:

    # Displaying menu
    print("\n===== BANK MENU =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    # Taking user choice
    choice = int(input("Enter your choice: "))

    # Deposit option
    if choice == 1:

        amount = float(input("Enter amount to deposit: "))

        if amount > 0:
            balance += amount
            print("Amount Deposited Successfully.")
            print("Current Balance =", balance)

        else:
            print("Please enter a valid amount.")

    # Withdraw option
    elif choice == 2:

        amount = float(input("Enter amount to withdraw: "))

        if amount <= balance:
            balance -= amount
            print("Amount Withdrawn Successfully.")
            print("Current Balance =", balance)

        else:
            print("Insufficient Balance.")

    # Check balance option
    elif choice == 3:

        print("Current Balance =", balance)

    # Exit option
    elif choice == 4:

        print("Thank You for Using Banking Application.")
        break

    # Invalid choice
    else:

        print("Invalid Choice. Please try again.")

"""
Sample Output:

===== BANK MENU =====
1. Deposit Money
2. Withdraw Money
3. Check Balance
4. Exit

Enter your choice: 1
Enter amount to deposit: 5000
Amount Deposited Successfully.
Current Balance = 5000

Enter your choice: 2
Enter amount to withdraw: 2000
Amount Withdrawn Successfully.
Current Balance = 3000

Enter your choice: 3
Current Balance = 3000

Enter your choice: 4
Thank You for Using Banking Application.
"""