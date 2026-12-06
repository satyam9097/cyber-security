import unittest
from password_checker import calculate_entropy, evaluate_password_strength, contains_common_word

class TestPasswordChecker(unittest.TestCase):
    
    # टेस्ट 1: एंट्रॉपी कैलकुलेशन
    def test_entropy_calculation(self):
        self.assertGreater(calculate_entropy("P@ssw0rd!123"), 0)
        self.assertEqual(calculate_entropy(""), 0.0) 

    # टेस्ट 2: पासवर्ड स्ट्रेंथ और सुझाव
    def test_strength_evaluation(self):
        # मज़बूत पासवर्ड (स्कोर 4 होना चाहिए)
        score, _ = evaluate_password_strength("S3cur3P@ssw0rd!")
        self.assertEqual(score, 4) 
        
        # कमज़ोर पासवर्ड (कॉमन वर्ड होने पर स्कोर 0 होना चाहिए)
        score, suggestions = evaluate_password_strength("password123")
        self.assertEqual(score, 0)
        self.assertTrue(any("common" in s.lower() for s in suggestions))

    # टेस्ट 3: कॉमन वर्ड डिटेक्शन
    def test_common_word_detection(self):
        self.assertTrue(contains_common_word("myPassword123"))
        self.assertFalse(contains_common_word("X9$kL!2p"))

if __name__ == '__main__':
    unittest.main()