import unittest
from password_checker import calculate_entropy, evaluate_password_strength, contains_common_word

class TestPasswordChecker(unittest.TestCase):
    
    def test_entropy_calculation(self):
        self.assertGreater(calculate_entropy("P@ssw0rd!123"), 0)
        self.assertEqual(calculate_entropy(""), 0.0) 

    def test_strength_evaluation(self):
        score, _ = evaluate_password_strength("S3cur3P@ssw0rd!")
        self.assertEqual(score, 4) 
        
        score, suggestions = evaluate_password_strength("password123")
        self.assertEqual(score, 0)
        self.assertTrue(any("common" in s.lower() for s in suggestions))

    def test_common_word_detection(self):
        self.assertTrue(contains_common_word("myPassword123"))
        self.assertFalse(contains_common_word("X9$kL!2p"))

if __name__ == '__main__':
    unittest.main()