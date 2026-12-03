import tempfile
import unittest
from pathlib import Path
from app import app

class ShiftPlannerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        app.config.update(TESTING=True, DATABASE=str(Path(self.tmp.name)/'test.db'))
        self.client = app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, name='Maria Silva', day='2026-12-07', shift='Morning'):
        return self.client.post('/add', data={'employee':name,'work_date':day,'shift_type':shift}, follow_redirects=True)

    def test_home(self):
        self.assertEqual(self.client.get('/').status_code, 200)

    def test_add_and_persistence(self):
        self.assertIn(b'Shift added', self.add().data)
        self.assertIn(b'Maria Silva', self.client.get('/').data)

    def test_empty_name(self):
        self.assertIn(b'Enter an employee name', self.add(name=' ').data)

    def test_duplicate(self):
        self.add()
        self.assertIn(b'already has that shift', self.add().data)

    def test_edit(self):
        self.add()
        r = self.client.post('/edit/1', data={'employee':'Daniel Costa','work_date':'2026-12-08','shift_type':'Night'}, follow_redirects=True)
        self.assertIn(b'Daniel Costa', r.data)
        self.assertNotIn(b'<td>Maria Silva</td>', r.data)

    def test_delete(self):
        self.add()
        r = self.client.post('/delete/1', follow_redirects=True)
        self.assertNotIn(b'<td>Maria Silva</td>', r.data)

    def test_invalid_date(self):
        self.assertIn(b'Choose a valid date', self.add(day='wrong').data)

if __name__ == '__main__': unittest.main()
