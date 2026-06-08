from students.validation import validate_name

def add_student():

    name = input("Enter student name: ")

    if validate_name(name):

        file = open("data/students.txt", "a")

        file.write(name + "\n")

        file.close()

        print("Student added")

    else:

        print("Invalid name")


def view_students():

    file = open("data/students.txt", "r")

    print("\nStudent List")

    for student in file:

        print(student.strip())

    file.close()