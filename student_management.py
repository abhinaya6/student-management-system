students = []


def add_student():

    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    branch = input("Enter Branch: ")
    marks = input("Enter Marks: ")

    student = {
        "id": student_id,
        "name": name,
        "branch": branch,
        "marks": marks
    }

    students.append(student)

    print("Student Added Successfully!")


def view_students():

    if len(students) == 0:
        print("No Students Available")
        return

    print("\nStudent Records")

    for student in students:

        print("---------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])


def search_student():

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Branch:", student["branch"])
            print("Marks:", student["marks"])

            return

    print("Student Not Found")


def delete_student():

    delete_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == delete_id:

            students.remove(student)

            print("Student Deleted Successfully")
            return

    print("Student Not Found")


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")