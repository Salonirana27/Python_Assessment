# Python Program for Contact Management System
# using List and Dictionary

# Empty list to store contacts
contacts = []

# Menu-driven program
while True:

    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Display All Contacts")
    print("6. Exit")

    # Taking user choice
    choice = int(input("Enter your choice: "))

    # Add Contact
    if choice == 1:

        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")

        # Creating dictionary
        contact = {
            "Name": name,
            "Phone": phone
        }

        # Adding contact to list
        contacts.append(contact)

        print("Contact added successfully.")

    # Update Contact
    elif choice == 2:

        search_name = input("Enter name to update: ")

        found = False

        for contact in contacts:

            if contact["Name"].lower() == search_name.lower():

                new_phone = input("Enter new phone number: ")

                contact["Phone"] = new_phone

                print("Contact updated successfully.")

                found = True

                break

        if found == False:
            print("Contact not found.")

    # Search Contact
    elif choice == 3:

        search_name = input("Enter name to search: ")

        found = False

        for contact in contacts:

            if contact["Name"].lower() == search_name.lower():

                print("\nContact Found:")
                print("Name :", contact["Name"])
                print("Phone:", contact["Phone"])

                found = True

                break

        if found == False:
            print("Contact not found.")

    # Delete Contact
    elif choice == 4:

        delete_name = input("Enter name to delete: ")

        found = False

        for contact in contacts:

            if contact["Name"].lower() == delete_name.lower():

                contacts.remove(contact)

                print("Contact deleted successfully.")

                found = True

                break

        if found == False:
            print("Contact not found.")

    # Display All Contacts
    elif choice == 5:

        if len(contacts) == 0:

            print("No contacts available.")

        else:

            print("\nAll Contacts:\n")

            for contact in contacts:

                print("Name :", contact["Name"])
                print("Phone:", contact["Phone"])
                print()

    # Exit Program
    elif choice == 6:

        print("Exiting Contact Management System.")
        break

    # Invalid Choice
    else:

        print("Invalid choice. Please try again.")

"""
Sample Output:

===== CONTACT MANAGEMENT SYSTEM =====
1. Add Contact
2. Update Contact
3. Search Contact
4. Delete Contact
5. Display All Contacts
6. Exit

Enter your choice: 1
Enter Name: Rahul
Enter Phone Number: 9876543210
Contact added successfully.

Enter your choice: 5

All Contacts:

Name : Rahul
Phone: 9876543210

Enter your choice: 6
Exiting Contact Management System.
"""