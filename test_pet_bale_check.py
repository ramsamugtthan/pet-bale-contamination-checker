import unittest
import pet_bale_check

class TestPetBaleCheck(unittest.TestCase):
    def test_grade_assignment(self) -> None:
        self.assertEqual(pet_bale_check.evaluate_bale(96.0, 0.01, 1.0, 2.0)["grade"], "A")
        self.assertEqual(pet_bale_check.evaluate_bale(90.0, 0.1, 2.0, 6.0)["grade"], "B")
        rej = pet_bale_check.evaluate_bale(75.0, 1.2, 6.0, 15.0)
        self.assertEqual(rej["grade"], "REJECT")
        self.assertEqual(len(rej["issues"]), 4)

if __name__ == "__main__":
    unittest.main()
