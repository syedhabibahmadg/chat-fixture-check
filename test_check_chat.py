import io
import unittest
from check_chat import check


class FixtureTests(unittest.TestCase):
    def test_valid_conversation(self):
        self.assertEqual(check(io.StringIO(
            '{"role":"system","content":"Be brief"}\n'
            '{"role":"user","content":"Hi"}\n'
            '{"role":"assistant","content":"Hello"}\n'
        )), [])

    def test_reports_physical_lines(self):
        errors = check(io.StringIO(
            '\n{\n{"role":[],"content":"Hi"}\n'
            '{"role":"assistant","content":""}\n'
            '{"role":"system","content":"late"}\n'
        ))
        self.assertEqual([line for line, _ in errors], [2, 3, 4, 4, 5])
        self.assertTrue(all("late" not in message for _, message in errors))

    def test_empty_fixture(self):
        self.assertEqual(check(["\n"]), [(0, "fixture has no messages")])
