import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from models import Student, Course
from storage import save_data, load_data


class StorageTests(unittest.TestCase):
    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            with patch("storage.FILE_NAME", path):
                self.assertEqual(load_data(), ([], []))
                s = Student(1, "Asha", 20)
                c = Course(1, "Python")
                s.enroll(c.name)
                c.add_student(s.record_id)
                save_data([s], [c])
                self.assertTrue(path.exists())
                students, courses = load_data()
                self.assertEqual(students[0].to_dict(), s.to_dict())
                self.assertEqual(courses[0].to_dict(), c.to_dict())


if __name__ == "__main__":
    unittest.main()
