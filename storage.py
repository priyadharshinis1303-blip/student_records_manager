import json
from models import Student, Course
FILE_NAME = "data.json"

def save_data(students, courses):
    data = {
        "students": [