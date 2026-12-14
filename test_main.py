import unittest
import main

class TestEntry(unittest.TestCase):
    def test_gate(self):
        line = main.pick()
        self.assertTrue(1 <= len(line) <= 280)
        self.assertEqual(line.strip(), line)
        self.assertNotIn("\n", line)
    def test_pool_size_and_unique(self):
        lines = [c[0] for c in main.CANDIDATES]
        self.assertGreaterEqual(len(lines), 30)
        self.assertEqual(len(lines), len(set(lines)))
    def test_winner_is_top_scored(self):
        best = max(main.score(c) for c in main.CANDIDATES)
        self.assertEqual(main.score([c for c in main.CANDIDATES if c[0] == main.pick()][0]), best)
    def test_no_stock_mechanisms(self):
        line = main.pick().lower()
        for word in ("traffic", "dog", "sick", "alarm", "computer crashed"):
            self.assertNotIn(word, line)

if __name__ == "__main__":
    unittest.main()
