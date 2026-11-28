from pathlib import Path
import unittest


class FixtureTest(unittest.TestCase):
    def test_fixture_message(self):
        message = Path(__file__).with_name("message.txt").read_text().strip()
        self.assertTrue(message.startswith("Synthetic SDLC-0051"))
