import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clipagents.supervisor import parse_line  # noqa: E402


class TestParseLine(unittest.TestCase):
    def test_parse_line_with_segment(self):
        job = parse_line("https://x.com/v :: cap #tag :: 126-138:POV test|421-433:hello")
        self.assertEqual(job["url"], "https://x.com/v")
        self.assertEqual(job["caption"], "cap #tag")
        self.assertEqual(job["segments"][0], {"start": 126.0, "end": 138.0, "overlay": "POV test"})
        self.assertEqual(job["segments"][1], {"start": 421.0, "end": 433.0, "overlay": "hello"})

    def test_parse_line_no_segment(self):
        job = parse_line("https://x.com/v :: just caption")
        self.assertEqual(job["segments"], [])
        self.assertEqual(job["url"], "https://x.com/v")

    def test_parse_line_bad(self):
        self.assertIsNone(parse_line("not a url :: cap"))


if __name__ == "__main__":
    unittest.main()
