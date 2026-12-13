
import unittest
from search import get_next_medications
import medications as m

#python -m unittest -v test_search.py

class TestGetNextMedications(unittest.TestCase):

    def test_returns_next_incomplete_medication(self):
        test_medications = [
            {"name": "Vitamin C", "time": "08:00", "completed": True},
            {"name": "B12", "time": "12:00", "completed": False},
        ]

        result = get_next_medications(
            test_medications,
            m.convert_to_minutes("10:00")
        )

        self.assertEqual(
            [med["name"] for med in result],
            ["B12"]
        )

    def test_returns_multiple_meds(self):
        test_medications = [
            {"name": "B12", "time": "12:00", "completed": False},
            {"name": "Fish Oil", "time": "12:00", "completed": False},
            {"name": "Iron", "time": "14:00", "completed": False}
        ]

        result = get_next_medications(
            test_medications,
            m.convert_to_minutes("10:00")
        )

        self.assertEqual(
            [med["name"] for med in result],
            ["B12", "Fish Oil"]
        )

    def test_skips_completed_time_slot(self):
        test_medications = [
            {"name": "Vitamin C", "time": "08:00", "completed": True},
            {"name": "B12", "time": "12:00", "completed": True},
            {"name": "Fish Oil", "time": "12:00", "completed": True},
            {"name": "Iron", "time": "14:00", "completed": False}
        ]

        result = get_next_medications(
            test_medications,
            m.convert_to_minutes("10:00")
        )

        self.assertEqual(
            [med["name"] for med in result],
            ["Iron"]
        )

    def test_returns_empty_list_when_all_completed(self):
        test_medications = [
            {"name": "Vitamin C", "time": "08:00", "completed": True},
            {"name": "B12", "time": "12:00", "completed": True},
            {"name": "Fish Oil", "time": "12:00", "completed": True}
        ]

        result = get_next_medications(
            test_medications,
            m.convert_to_minutes("10:00")
        )

        self.assertEqual(
            result,
            []
        )

    def test_returns_empty_list_when_med_list_empty(self):
        test_medications = []

        result = get_next_medications(
            test_medications,
            m.convert_to_minutes("10:00")
        )

        self.assertEqual(
            result,
            []
        )
if __name__ == "__main__":
    unittest.main()
