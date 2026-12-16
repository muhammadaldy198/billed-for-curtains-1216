import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertTrue(LINE.strip())

    def test_single_sentence(self):
        self.assertEqual(LINE.count("."), 1)  # only the final period
        self.assertTrue(LINE.endswith("."))

    def test_receipt_chain(self):
        self.assertIn("7:03", LINE)
        self.assertIn("landlord", LINE)
        self.assertTrue(LINE.endswith("curtains."))

    def test_economical(self):
        self.assertLessEqual(len(LINE), 85)


if __name__ == "__main__":
    unittest.main()
