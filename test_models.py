import unittest
from models import Record, Student, Course


class ModelTests(unittest.TestCase):
    def test_inheritance_and_enrollment(self):
        s = Student(1, "Asha", 20)
        c = Course(1, "Python")
        self.assertIsInstance(s, Record)
        self.assertIsInstance(c, Record)
        s.enroll(c.name)
        c.add_student(s.record_id)
        s.enroll(c.name)
        c.add_student(s.record_id)
        self.assertEqual(s.to_dict(), {
            "id": 1, "name": "Asha", "age": 20, "courses": ["Python"]
        })
        self.assertEqual(c.to_dict(), {
            "id": 1, "name": "Python", "students": [1]
        })

    def test_independent_lists(self):
        a = Student(1, "Asha", 20)
        b = Student(2, "Ravi", 21)
        a.enroll("Python")
        self.assertEqual(b.courses, [])


if __name__ == "__main__":
    unittest.main()
