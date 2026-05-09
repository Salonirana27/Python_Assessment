# Python Program for ATM simulation
# that locks account after three invalid PIN attempts

correct_pin = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:

    pin = input("Enter your ATM PIN: ")

    if pin == correct_pin:
        print("\nPIN Verified Successfully.")
        print("Welcome to ATM.")
        break

    else:
        attempts += 1
        remaining = max_attempts - attempts

        print("Invalid PIN.")

        if remaining > 0:
            print("Remaining Attempts:", remaining)

        else:
            print("\nAccount Locked due to three invalid attempts.")

"""
Sample Output:

Enter your ATM PIN: 1111
Invalid PIN.
Remaining Attempts: 2

Enter your ATM PIN: 2222
Invalid PIN.
Remaining Attempts: 1

Enter your ATM PIN: 1234

PIN Verified Successfully.
Welcome to ATM.
"""