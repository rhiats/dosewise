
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

    def test_target_time_is_before_first_med(self):
        test_medications = [
            {"id": 1, "name": "Iron", "time": "02:00", "completed": False},
            {"id": 2, "name": "Vitamin C", "time": "08:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": False},
            {"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False},
            {"id": 5, "name": "Calcium", "time": "18:00", "completed": False}
        ]

        m_lst=get_next_medications(test_medications, m.convert_to_minutes("01:00"))

        self.assertEqual(
            m_lst,[{"id": 1, "name": "Iron", "time": "02:00", "completed": False}]
        )
    
    def test_target_time_falls_between_scheduled_medications(self):
        test_medications = [
            {"id": 1, "name": "Iron", "time": "02:00", "completed": False},
            {"id": 2, "name": "Vitamin C", "time": "08:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": False},
            {"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False},
            {"id": 5, "name": "Calcium", "time": "18:00", "completed": False}
        ]

        m_lst=get_next_medications(test_medications, m.convert_to_minutes("10:00"))

        self.assertEqual(
            m_lst,[{"id": 3, "name": "B12", "time": "12:00", "completed": False},{"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False}]
        )

    def test_target_time_exactly_matches_a_medication_scheduled_time(self):
        test_medications = [
            {"id": 1, "name": "Iron", "time": "02:00", "completed": False},
            {"id": 2, "name": "Vitamin C", "time": "08:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": False},
            {"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False},
            {"id": 5, "name": "Calcium", "time": "18:00", "completed": False}
        ]

        m_lst=get_next_medications(test_medications, m.convert_to_minutes("12:00"))

        self.assertEqual(
            m_lst,[{"id": 3, "name": "B12", "time": "12:00", "completed": False},{"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False}]
        )
    
    def test_all_med_at_the_nxt_sched_time_complete(self):
        test_medications = [
            {"id": 1, "name": "Iron", "time": "02:00", "completed": False},
            {"id": 2, "name": "Vitamin C", "time": "08:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": True},
            {"id": 4, "name": "Fish Oil", "time": "12:00", "completed": True},
            {"id": 5, "name": "Calcium", "time": "18:00", "completed": False}
        ]

        m_lst=get_next_medications(test_medications, m.convert_to_minutes("12:00"))

        self.assertEqual(
            m_lst,[{"id": 5, "name": "Calcium", "time": "18:00", "completed": False}]
        )

    def test_no_med_remain_for_day(self):
        test_medications = [
            {"id": 1, "name": "Iron", "time": "02:00", "completed": False},
            {"id": 2, "name": "Vitamin C", "time": "08:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": True},
            {"id": 4, "name": "Fish Oil", "time": "12:00", "completed": True},
            {"id": 5, "name": "Calcium", "time": "18:00", "completed": False}
        ]

        m_lst=get_next_medications(test_medications, m.convert_to_minutes("20:00"))

        self.assertEqual(
            m_lst,[]
        )

    def test_time_slot_with_one_incomlpete(self):
        test_medications = [
            {"id": 1, "name": "Iron", "time": "02:00", "completed": False},
            {"id": 2, "name": "Vitamin C", "time": "08:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": True},
            {"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False},
            {"id": 5, "name": "Calcium", "time": "18:00", "completed": False}
        ]

        m_lst=get_next_medications(test_medications, m.convert_to_minutes("12:00"))

        self.assertEqual(
            m_lst,[{"id": 4, "name": "Fish Oil", "time": "12:00", "completed": False}]
        )
if __name__ == "__main__":
    unittest.main()
