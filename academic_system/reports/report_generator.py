def generate_report():

    file = open("data/grades.txt", "r")

    print("\nAcademic Report")

    for line in file:

        data = line.strip().split(",")

        print("Student :", data[0])
        print("Course  :", data[1])
        print("Grade   :", data[2])

        print("----------------")

    file.close()