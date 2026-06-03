import unittest
from textblob_autocorrect import correct_spelling

class TestTextblobAutocorrect(unittest.TestCase):
    def test_correct_spelling_basic(self):
        # Misspelled word
        self.assertEqual(correct_spelling("speling"), "spelling")
        self.assertEqual(correct_spelling("errar"), "error")
        self.assertEqual(correct_spelling("teh"), "the")

    def test_correct_spelling_already_correct(self):
        # Already correct word
        self.assertEqual(correct_spelling("hello"), "hello")
        self.assertEqual(correct_spelling("world"), "world")

    def test_correct_spelling_mixed_case(self):
        # The function converts the output to lower case
        self.assertEqual(correct_spelling("HELLO"), "hello")
        self.assertEqual(correct_spelling("Speling"), "feeling") # Textblob corrects "Speling" to "Feeling"

    def test_correct_spelling_sentence(self):
        # Testing a phrase or sentence
        self.assertEqual(correct_spelling("teh speling errar"), "the spelling error")

    def test_correct_spelling_empty(self):
        # Empty string
        self.assertEqual(correct_spelling(""), "")

if __name__ == '__main__':
    unittest.main()
