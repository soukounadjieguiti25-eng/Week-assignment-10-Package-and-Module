from students.student_manager import add_student
from students.student_manager import view_students

from courses.course_manager import add_course
from courses.course_manager import view_courses

from grades.grade_manager import add_grade

from reports.report_generator import generate_report


while True:

    print("\n===== MENU =====")

    print("1. Add Student")

    print("2. View Students")

    print("3. Add Course")

    print("4. View Courses")

    print("5. Add Grade")

    print("6. Generate Report")

    print("7. Exit")

    choice = input("Choose Menu: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        view_students()

    elif choice == "3":

        add_course()

    elif choice == "4":

        view_courses()

    elif choice == "5":

        add_grade()

    elif choice == "6":

        generate_report()

    elif choice == "7":

        print("Program Finished")

        break

    else:

        print("Wrong Choice")