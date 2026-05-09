# Python Program for Mini Student Management System
# using Functions, Dictionary, File Handling,
# Exception Handling, and Pandas

# Importing pandas library
import pandas as pd

# Dictionary to store student records
students = {}

# Function to add student
def add_student():

    try:

        roll_no = int(input("Enter Roll Number: "))

        name = input("Enter Student Name: ")

        marks = float(input("Enter Marks: "))

        # Storing data in dictionary
        students[roll_no] = {
            "Name": name,
            "Marks": marks
        }

        print("Student added successfully.")

    except ValueError:

        print("Invalid input. Please enter correct data.")


# Function to display students
def display_students():

    if len(students) == 0:

        print("No student records found.")

    else:

        print("\nStudent Records:\n")

        for roll_no, details in students.items():

            print("Roll No :", roll_no)
            print("Name    :", details["Name"])
            print("Marks   :", details["Marks"])
            print()


# Function to save records into file
def save_to_file():

    try:

        file = open("students.txt", "w")

        for roll_no, details in students.items():

            file.write(
                str(roll_no) + "," +
                details["Name"] + "," +
                str(details["Marks"]) + "\n"
            )

        file.close()

        print("Records saved to file successfully.")

    except Exception as e:

        print("Error while saving file:", e)


# Function to generate report using Pandas
def generate_report():

    try:

        # Reading text file using pandas
        df = pd.read_csv(
            "students.txt",
            names=["Roll_No", "Name", "Marks"]
        )

        print("\nStudent Report:\n")
        print(df)

        print("\nAverage Marks =", df["Marks"].mean())

        print("Highest Marks =", df["Marks"].max())

    except FileNotFoundError:

        print("Student file not found.")

    except Exception as e:

        print("Error:", e)


# Menu-driven program
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Save Records to File")
    print("4. Generate Report")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # Add student
    if choice == 1:

        add_student()

    # Display students
    elif choice == 2:

        display_students()

    # Save file
    elif choice == 3:

        save_to_file()

    # Generate report
    elif choice == 4:

        generate_report()

    # Exit
    elif choice == 5:

        print("Exiting Student Management System.")
        break

    # Invalid choice
    else:

        print("Invalid choice. Please try again.")

"""
Sample Output:

===== STUDENT MANAGEMENT SYSTEM =====
1. Add Student
2. Display Students
3. Save Records to File
4. Generate Report
5. Exit

Enter your choice: 1
Enter Roll Number: 101
Enter Student Name: Rahul
Enter Marks: 85
Student added successfully.

Enter your choice: 3
Records saved to file successfully.

Enter your choice: 4

Student Report:

   Roll_No    Name  Marks
0      101   Rahul   85.0

Average Marks = 85.0
Highest Marks = 85.0
"""