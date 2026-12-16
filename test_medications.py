import unittest
from medications import mark_medication_completed, add_medication, sort_medications_by_time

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
            {"id":2,"name": "B12", "time": "12:00", "completed": False}
        ]

        add_medication(test_medications, "Iron", "14:00")

        self.assertEqual(
            [med['name'] for med in test_medications if med['name']=='Iron'],['Iron']
        )

        self.assertEqual(
            [med['time'] for med in test_medications if med['name']=='Iron'],['14:00']
        )

        self.assertEqual(
            [med['completed'] for med in test_medications if med['name']=='Iron'],[False]
        )

        self.assertEqual(
            [med['id'] for med in test_medications if med['name']=='Iron'],[3]
        )

    def test_add_medication_empty_list(self):
        test_medications = []

        add_medication(test_medications, "Vitamin D", "09:00")

        self.assertEqual(
            [med['name'] for med in test_medications if med['name']=='Vitamin D'],['Vitamin D']
        )

        self.assertEqual(
            [med['time'] for med in test_medications if med['name']=='Vitamin D'],['09:00']
        )

        self.assertEqual(
            [med['completed'] for med in test_medications if med['name']=='Vitamin D'],[False]
        )

        self.assertEqual(
            [med['id'] for med in test_medications if med['name']=='Vitamin D'],[1]
        )

    def test_add_med_increment_id(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": False},
            {"id":2,"name": "B12", "time": "12:00", "completed": False},
            {"id":3,"name": "Iron", "time": "12:00", "completed": False}
        ]

        add_medication(test_medications, "Vitamin D", "14:00")

        self.assertEqual(
            [med['id'] for med in test_medications if med['name']=='Vitamin D'],[4]
        )

    def test_add_medication_increment_skip(self):
        test_medications = [
            {"id":1,"name": "Vitamin C", "time": "08:00", "completed": False},
            {"id":3,"name": "Iron", "time": "12:00", "completed": False}
        ]

        add_medication(test_medications, "Vitamin D", "09:00")

        self.assertEqual(
            [med['name'] for med in test_medications if med['name']=='Vitamin D'],['Vitamin D']
        )

        self.assertEqual(
            [med['time'] for med in test_medications if med['name']=='Vitamin D'],['09:00']
        )

        self.assertEqual(
            [med['completed'] for med in test_medications if med['name']=='Vitamin D'],[False]
        )

        self.assertEqual(
            [med['id'] for med in test_medications if med['name']=='Vitamin D'],[4]
        )

class TestSortFunc(unittest.TestCase):

    def test_sort_func(self):
        test_meds = [
            {"id": 1, "name": "Vitamin C", "time": "8:00", "completed": False},
            {"id": 2, "name": "Iron", "time": "2:00", "completed": False},
            {"id": 3, "name": "B12", "time": "12:00", "completed": False}
        ]
        meds = sort_medications_by_time(test_meds)

        self.assertEqual(
            [med['name'] for med in meds],["Iron", "Vitamin C", "B12"]
        )

    def test_sort_func_same_time(self):
        test_meds = [
            {"id": 1, "name": "Vitamin C", "time": "8:00", "completed": False},
            {"id": 2, "name": "B12", "time": "12:00", "completed": False},
            {"id": 3, "name": "Fish Oil", "time": "12:00", "completed": False},
            {"id": 4, "name":"Iron", "time": "2:00", "completed":False}
        ]
        meds = sort_medications_by_time(test_meds)

        self.assertEqual(
            [med['name'] for med in meds],["Iron","Vitamin C","B12","Fish Oil"]
        )    

if __name__ == "__main__":
    unittest.main()