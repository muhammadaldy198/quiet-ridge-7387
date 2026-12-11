"""Unit checks for the one-line standup output."""

import unittest
from pathlib import Path

import main

CAP = 160


class OutputGate(unittest.TestCase):
    def test_length_window(self):
        text = main.TEXT
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), CAP)
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertTrue(text.endswith("did."))
        print("length=%d" % len(text))

    def test_reported_buckets(self):
        text = main.TEXT
        self.assertTrue(text.startswith("Shipped PR #5512"))
        self.assertIn("working on auth", text)
        self.assertIn("09:30 standup", text)
        self.assertIn("09:12", text)
        self.assertIn("52k tokens", text)
        self.assertIn("more than building it did", text)

    def test_file_round_trip(self):
        main.main()
        written = Path("/output/entry.txt").read_text(encoding="utf-8")
        self.assertEqual(written, main.TEXT)


if __name__ == "__main__":
    OutputGate("test_length_window").run()
    OutputGate("test_reported_buckets").run()
    OutputGate("test_file_round_trip").run()
    print("ok")
