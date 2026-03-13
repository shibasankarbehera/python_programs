def add_student():
    roll = input("Enter Roll Number: ")
    try:
        file = open("students.txt", "r")
        lines = file.readlines()
        file.close()

        for line in lines:
            existing_roll = line.strip().split(",")[0]
            if roll == existing_roll:
                print("Roll Number already exists.")
                return
    except FileNotFoundError:
        pass

    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    file = open("students.txt", "a")
    file.write(roll + "," + name + "," + marks + "\n")
    file.close()

    print("Student Record Added Successfully.")


def display_students():
    try:
        file = open("students.txt", "r")
        data = file.readlines()
        file.close()

        print("\nStudent Records:")
        for line in data:
            roll, name, marks = line.strip().split(",")
            print("Roll:", roll, " Name:", name, " Marks:", marks)

    except FileNotFoundError:
        print("No records found.")


def update_marks():
    roll_no = input("Enter Roll Number to update: ")
    updated = False

    file = open("students.txt", "r")
    lines = file.readlines()
    file.close()

    file = open("students.txt", "w")

    for line in lines:
        roll, name, marks = line.strip().split(",")

        if roll == roll_no:
            new_marks = input("Enter New Marks: ")
            file.write(roll + "," + name + "," + new_marks + "\n")
            updated = True
        else:
            file.write(line)

    file.close()

    if updated:
        print("Marks Updated Successfully.")
    else:
        print("Student not found.")


while True:
    print("\n1. Add Student Record")
    print("2. Display All Students")
    print("3. Update Student Marks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        update_marks()
    elif choice == "4":
        print("Program Exited.")
        break
    else:
        print("Invalid Choice")