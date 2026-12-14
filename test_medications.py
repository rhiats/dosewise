import unittest
from medications import mark_medication_completed

#python -m unittest -v test_medications.py

class TestMarkMedicationCompleted(unittest.TestCase):
    def test_marks_correct_medication_completed(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": True},
            {"id":2,"name": "B12", "time": "12:00", "completed": False},
            {"id":3,"name": "Iron", "time": "12:00", "completed": False}
        ]

        result = mark_medication_completed(
            test_medications,
            3
        )

        self.assertIs(
            test_medications["id"][3],True
        )
        self.assertIs(
            test_medications["id"][1],False
        )
        self.assertIs(
            test_medications["id"][2],False
        )
if __name__ == "__main__":
    unittest.main()