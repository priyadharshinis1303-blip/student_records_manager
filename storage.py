import json
from pathlib import Path
from models import Student, Course

FILE_NAME = Path(__file__).with_name("data.json")


def save_data(students, courses):
    data = {
        "students": [s.to_dict() for s in students],
        "courses": [c.to_dict() for c in courses]
    }
    path = Path(FILE_NAME)
    temp = path.with_suffix(".tmp")
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    temp.replace(path)


def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return [], []

    students = []
    for d in data["students"]:
        students.append(Student(d["id"], d["name"], d["age"], d["courses"]))

    courses = []
    for d in data["courses"]:
        courses.append(Course(d["id"], d["name"], d["students"]))

    return students, courses
