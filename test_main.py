import unittest, json
from pathlib import Path
from main import run


class Checks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("sample.json").read_text(encoding="utf8"))

    def test_demo(self):
        result = run(self.data)
        self.assertTrue(result)
        json.dumps(result, allow_nan=False)

    def test_constant(self):
        self.assertEqual(run(dict(units=[9] * 42, on_hand=3))["order"], 6)

    def test_short(self):
        self.assertRaises(ValueError, run, dict(units=[1]))
