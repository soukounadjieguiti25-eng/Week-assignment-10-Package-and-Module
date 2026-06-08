def add_course():

    course = input("Enter course name: ")

    file = open("data/courses.txt", "a")

    file.write(course + "\n")

    file.close()

    print("Course added")


def view_courses():

    file = open("data/courses.txt", "r")

    print("\nCourse List")

    for course in file:

        print(course.strip())

    file.close()