import unittest
import tempfile
from pathlib import Path
from io import StringIO
from unittest.mock import patch
from main import main
from storage import load_data


class MenuTests(unittest.TestCase):
    def run_menu(self, entries):
        with patch("builtins.input", side_effect=entries):
            with patch("sys.stdout", new_callable=StringIO) as output:
                main()
                return output.getvalue()

    def test_all_operations_and_restart(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch("storage.FILE_NAME", Path(folder) / "data.json"):
                output = self.run_menu([
                    "wrong", "1", "", "1", "Asha", "abc", "-2", "20",
                    "1", "Ravi", "21", "1", "Meena", "22",
                    "2", "6", "Python", "6", "Django",
                    "7", "1", "1", "7", "2", "2", "7", "1", "1",
                    "3", "ASHA", "4", "2", "Ravi Kumar", "23",
                    "5", "1", "8", "0"
                ])
                for message in [
                    "Choose a number from the menu", "Name cannot be empty",
                    "Numbers only, try again", "Age must be positive",
                    "Student added", "Asha, age 20", "Course added",
                    "Student enrolled successfully", "Student already enrolled",
                    "1. Asha", "Student updated", "Student deleted",
                    "1. Python, students: []", "Thank you!"
                ]:
                    self.assertIn(message, output)
                students, courses = load_data()
                self.assertEqual([s.name for s in students], ["Ravi Kumar", "Meena"])
                self.assertEqual(students[0].age, 23)
                self.assertEqual(students[0].courses, ["Django"])
                self.assertEqual(courses[0].students, [])
                self.assertEqual(courses[1].students, [2])
                output = self.run_menu(["2", "8", "0"])
                self.assertIn("Ravi Kumar, age 23", output)
                self.assertIn("Django, students: [2]", output)

    def test_invalid_ids_and_empty_fields(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch("storage.FILE_NAME", Path(folder) / "data.json"):
                output = self.run_menu([
                    "2", "8", "4", "999", "5", "999",
                    "7", "999", "999", "6", "", "3", "nobody",
                    "0"
                ])
                for message in ["No students yet", "No courses yet",
                                "No such student", "Student or course not found",
                                "Name cannot be empty", "No match"]:
                    self.assertIn(message, output)


if __name__ == "__main__":
    unittest.main()
