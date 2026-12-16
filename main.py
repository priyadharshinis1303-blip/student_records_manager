from models import Student, Course
from storage import save_data, load_data


def get_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Numbers only, try again")


def get_age(prompt):
    while True:
        age = get_number(prompt)
        if age > 0:
            return age
        print("Age must be positive")


def next_id(items):
    biggest = 0
    for item in items:
        if item.record_id > biggest:
            biggest = item.record_id
    return biggest + 1


def find_by_id(items, record_id):
    for item in items:
        if item.record_id == record_id:
            return item
    return None


def add_student(students):
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty")
        return
    age = get_age("Age: ")
    students.append(Student(next_id(students), name, age))
    print("Student added")


def list_students(students):
    if not students:
        print("No students yet")
    for s in students:
        print(f"{s.record_id}. {s.name}, age {s.age}, courses: {s.courses}")


def search_students(students):
    text = input("Search name: ").strip().lower()
    if not text:
        print("Search name cannot be empty")
        return
    found = False
    for s in students:
        if text in s.name.lower():
            print(f"{s.record_id}. {s.name}")
            found = True
    if not found:
        print("No match")


def update_student(students):
    student = find_by_id(students, get_number("Student id: "))
    if student is None:
        print("No such student")
        return
    name = input("New name: ").strip()
    if not name:
        print("Name cannot be empty")
        return
    age = get_age("New age: ")
    student.name = name
    student.age = age
    print("Student updated")


def delete_student(students, courses):
    student = find_by_id(students, get_number("Student id: "))
    if student is None:
        print("No such student")
        return
    students.remove(student)
    for c in courses:
        if student.record_id in c.students:
            c.students.remove(student.record_id)
    print("Student deleted")


def add_course(courses):
    name = input("Course name: ").strip()
    if not name:
        print("Name cannot be empty")
        return
    for c in courses:
        if c.name.lower() == name.lower():
            print("Course already exists")
            return
    courses.append(Course(next_id(courses), name))
    print("Course added")


def enroll_student(students, courses):
    student = find_by_id(students, get_number("Student id: "))
    course = find_by_id(courses, get_number("Course id: "))
    if student is None or course is None:
        print("Student or course not found")
        return
    if course.name in student.courses and student.record_id in course.students:
        print("Student already enrolled")
        return
    student.enroll(course.name)
    course.add_student(student.record_id)
    print("Student enrolled successfully")


def list_courses(courses):
    if not courses:
        print("No courses yet")
    for c in courses:
        print(f"{c.record_id}. {c.name}, students: {c.students}")


def main():
    try:
        students, courses = load_data()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Unable to load data.json: {error}")
        print("Fix or restore the file before running the program again.")
        return

    while True:
        print("\nSTUDENT RECORDS MANAGER")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student")
        print("8. List Courses")
        print("0. Exit")

        try:
            choice = input("Choose: ").strip()

            if choice == "1":
                add_student(students)
            elif choice == "2":
                list_students(students)
            elif choice == "3":
                search_students(students)
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                delete_student(students, courses)
            elif choice == "6":
                add_course(courses)
            elif choice == "7":
                enroll_student(students, courses)
            elif choice == "8":
                list_courses(courses)
            elif choice == "0":
                save_data(students, courses)
                print("Thank you!")
                break
            else:
                print("Choose a number from the menu")
                continue

            save_data(students, courses)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting. Previously saved records are preserved.")
            break
        except OSError as error:
            print(f"Unable to save data: {error}")
            print("Please check the file and try again.")


if __name__ == "__main__":
    main()
