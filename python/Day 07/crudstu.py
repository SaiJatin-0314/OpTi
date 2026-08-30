students = []

student = {
    "id": 1,
    "Name": "Jatin",
    "Age": 21,
    "Branch": "CSM"
}

students.append(student)


def view():
    if len(students) == 0:
        print("Database is empty")
    else:
        for student in students:
            print(student)


def add():
    student = {
        "id": int(input("Enter ID: ")),
        "Name": input("Enter Name: "),
        "Age": int(input("Enter Age: ")),
        "Branch": input("Enter Branch: ")
    }

    students.append(student)
    print("Student added successfully!")


def delete():
    k_id = int(input("Enter ID to Remove: "))

    for student in students:
        if student["id"] == k_id:
            students.remove(student)
            print("Student deleted successfully!")
            break
    else:
        print("Student not found")


def edit():
    k_id = int(input("Enter ID to Edit: "))

    for student in students:
        if student["id"] == k_id:

            student["Name"] = input("Enter New Name: ")
            student["Age"] = int(input("Enter New Age: "))
            student["Branch"] = input("Enter New Branch: ")

            print("Student updated successfully!")
            break

    else:
        print("Student not found")


print("========================")
print("Student Database")
print("========================")
print("1. View DB")
print("2. Add Record")
print("3. Delete Record")
print("4. Edit Record")
print("5. Exit")


while True:

    choice = int(input("\nEnter Choice: "))

    if choice == 1:
        view()

    elif choice == 2:
        add()

    elif choice == 3:
        delete()

    elif choice == 4:
        edit()

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")