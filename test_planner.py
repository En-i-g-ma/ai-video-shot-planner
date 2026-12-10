import json
from pathlib import Path
import tempfile
import unittest
from planner import plan, export

class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent / "examples/episode.json").read_text())
    def test_timeline(self):
        rows = plan(self.data)
        self.assertEqual([(r["start"], r["end"]) for r in rows], [(0,15),(15,30),(30,45),(45,60)])
    def test_duration_mismatch(self):
        self.data["duration_seconds"] = 61
        with self.assertRaises(ValueError): plan(self.data)
    def test_duplicate(self):
        self.data["shots"][1]["id"] = "01"
        with self.assertRaises(ValueError): plan(self.data)
    def test_bad_duration(self):
        self.data["shots"][1]["seconds"] = 0
        with self.assertRaises(ValueError): plan(self.data)
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            export(self.data, Path(d))
            self.assertIn("Continuity:", (Path(d)/"storyboard.md").read_text())
            self.assertEqual(len((Path(d)/"timeline.csv").read_text().splitlines()), 5)

if __name__ == "__main__": unittest.main()
