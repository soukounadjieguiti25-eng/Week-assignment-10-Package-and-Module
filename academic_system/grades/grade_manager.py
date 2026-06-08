def add_grade():

    student = input("Student Name: ")

    course = input("Course Name: ")

    grade = input("Grade: ")

    file = open("data/grades.txt", "a")

    file.write(student + "," + course + "," + grade + "\n")

    file.close()

    print("Grade saved")