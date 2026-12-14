import unittest
from medications import mark_medication_completed

#python -m unittest -v test_medications.py

class TestMarkMedicationCompleted(unittest.TestCase):
    def test_marks_correct_medication_completed(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": False},
            {"id":2,"name": "B12", "time": "12:00", "completed": False},
            {"id":3,"name": "Iron", "time": "12:00", "completed": False}
        ]

        mark_medication_completed(
            test_medications,
            3
        )

        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==3],[True]
        )
        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==1],[False]
        )
        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==2],[False]
        )

    def test_medication_id_not_found(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": False},
            {"id":2,"name": "B12", "time": "12:00", "completed": False},
            {"id":3,"name": "Iron", "time": "12:00", "completed": False}
        ]

        result = mark_medication_completed(
            test_medications,
            4
        )

        self.assertEqual(
            result,None
        )

    def test_medication_id_already_completed(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": True},
        ]

        mark_medication_completed(
            test_medications,
            1
        )

        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==1],[True]
        )

class TestAddMedication(unittest.TestCase):
    def test_add_medication_successful(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": False},
            {"id":2,"name": "B12", "time": "12:00", "completed": False},
            {"id":3,"name": "Iron", "time": "12:00", "completed": False}
        ]

        mark_medication_completed(
            test_medications,
            3
        )

        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==3],[True]
        )
        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==1],[False]
        )
        self.assertEqual(
            [med['completed'] for med in test_medications if med['id']==2],[False]
        )

if __name__ == "__main__":
    unittest.main()