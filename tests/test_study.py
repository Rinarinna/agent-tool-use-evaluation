import unittest
from study import study as s


class StudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = s.run()

    def test_normalize(self):
        self.assertEqual(s.normalize('  Blue  CAR '), 'blue car')

    def test_order(self):
        case = dict(answer='a', expected='A', required=['x','y'], calls=['y','x'],
                    citations=[], evidence=[], budget=2)
        self.assertFalse(s.score(case)['passed'])

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            s.summarize([{'id':'x'}, {'id':'x'}])

    def test_failures(self):
        self.assertEqual(self.rows[0]['failures'], 'T02,T04,T06,T11,T12')
        self.assertAlmostEqual(self.rows[0]['passed'], 7/12, places=5)
