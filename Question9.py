# Python Program for Dictionary-Based Inventory Management System

# Empty dictionary to store inventory
# Format: product_name : quantity
inventory = {}

# Menu-driven program
while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Search Product")
    print("4. Display Low-Stock Items")
    print("5. Display All Products")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Add product
    if choice == 1:

        product_name = input("Enter product name: ")
        quantity = int(input("Enter product quantity: "))

        if product_name in inventory:
            print("Product already exists.")
        else:
            inventory[product_name] = quantity
            print("Product added successfully.")

    # Update quantity
    elif choice == 2:

        product_name = input("Enter product name to update: ")

        if product_name in inventory:
            quantity = int(input("Enter new quantity: "))
            inventory[product_name] = quantity
            print("Quantity updated successfully.")
        else:
            print("Product not found.")

    # Search product
    elif choice == 3:

        product_name = input("Enter product name to search: ")

        if product_name in inventory:
            print("Product Found")
            print("Product Name:", product_name)
            print("Quantity:", inventory[product_name])
        else:
            print("Product not found.")

    # Display low-stock items
    elif choice == 4:

        low_stock_limit = int(input("Enter low-stock limit: "))

        print("\nLow-Stock Items:")

        found = False

        for product, quantity in inventory.items():

            if quantity < low_stock_limit:
                print(product, ":", quantity)
                found = True

        if found == False:
            print("No low-stock items found.")

    # Display all products
    elif choice == 5:

        if len(inventory) == 0:
            print("Inventory is empty.")
        else:
            print("\nAll Products in Inventory:")
            for product, quantity in inventory.items():
                print(product, ":", quantity)

    # Exit
    elif choice == 6:

        print("Exiting Inventory Management System.")
        break

    # Invalid choice
    else:

        print("Invalid choice. Please try again.")

"""
Sample Output:

===== INVENTORY MANAGEMENT SYSTEM =====
1. Add Product
2. Update Quantity
3. Search Product
4. Display Low-Stock Items
5. Display All Products
6. Exit

Enter your choice: 1
Enter product name: Pen
Enter product quantity: 10
Product added successfully.

Enter your choice: 1
Enter product name: Pencil
Enter product quantity: 3
Product added successfully.

Enter your choice: 4
Enter low-stock limit: 5

Low-Stock Items:
Pencil : 3

Enter your choice: 6
Exiting Inventory Management System.
"""