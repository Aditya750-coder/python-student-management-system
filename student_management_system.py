students = {}

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    marks = input("Enter Marks: ")
    students[roll] = [name, branch, marks]
    print("Student Added Successfully")

def display_students():
    if not students:
        print("No student records found")
    else:
        for roll, data in students.items():
            print("Roll:", roll, "Name:", data[0], "Branch:", data[1], "Marks:", data[2])

def search_student():
    roll = input("Enter Roll No to Search: ")
    if roll in students:
        print("Student Details:", students[roll])
    else:
        print("Student Not Found")

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        break
    else:
        print("Invalid Choice")
