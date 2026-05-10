# Student Management System

students = {}

# Admin Login
username = "admin"
password = "1234"

print("===== ADMIN LOGIN =====")

u = input("Enter Username: ")
p = input("Enter Password: ")

if u == username and p == password:
    print("\nLogin Successful ✅")

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Mark Attendance")
        print("6. Add Marks")
        print("7. Exit")

        choice = input("Enter your choice: ")

        # Add Student
        if choice == "1":
            roll = input("Enter Roll Number: ")

            if roll in students:
                print("Student already exists!")
            else:
                name = input("Enter Name: ")
                age = input("Enter Age: ")

                students[roll] = {
                    "name": name,
                    "age": age,
                    "attendance": "Absent",
                    "marks": 0
                }

                print("Student Added Successfully ✅")

        # View Students
        elif choice == "2":

            if not students:
                print("No students found!")
            else:
                print("\n--- Student Records ---")

                for roll, data in students.items():
                    print(f"""
Roll No: {roll}
Name: {data['name']}
Age: {data['age']}
Attendance: {data['attendance']}
Marks: {data['marks']}
--------------------------
""")

        # Update Student
        elif choice == "3":
            roll = input("Enter Roll Number to Update: ")

            if roll in students:
                name = input("Enter New Name: ")
                age = input("Enter New Age: ")

                students[roll]["name"] = name
                students[roll]["age"] = age

                print("Student Updated Successfully ✅")

            else:
                print("Student Not Found!")

        # Delete Student
        elif choice == "4":
            roll = input("Enter Roll Number to Delete: ")

            if roll in students:
                del students[roll]
                print("Student Deleted Successfully ✅")

            else:
                print("Student Not Found!")

        # Attendance
        elif choice == "5":
            roll = input("Enter Roll Number: ")

            if roll in students:
                status = input("Enter Attendance (Present/Absent): ")
                students[roll]["attendance"] = status

                print("Attendance Updated ✅")

            else:
                print("Student Not Found!")

        # Marks
        elif choice == "6":
            roll = input("Enter Roll Number: ")

            if roll in students:
                marks = input("Enter Marks: ")
                students[roll]["marks"] = marks

                print("Marks Updated ✅")

            else:
                print("Student Not Found!")

        # Exit
        elif choice == "7":
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice!")

else:
    print("Invalid Username or Password ❌")