from pathlib import Path
import unittest

PAGE = Path(__file__).resolve().parents[1] / 'site' / '27.md'

class ProgrammeProposalTests(unittest.TestCase):
    def test_proposed_programme_covers_requested_elements(self):
        text = PAGE.read_text(encoding='utf-8')
        for marker in ('id="programme"', 'Revolution.Rocks', 'Pitch Stage', 'Art Hall',
                       '25–26 June', '10:00–13:00', 'Amondo', 'Community Stage',
                       'eight projects', 'audience vote', 'free to apply', 'subject to change'):
            with self.subTest(marker=marker):
                self.assertIn(marker, text)

if __name__ == '__main__':
    unittest.main()
