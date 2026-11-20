import json
import tempfile
import unittest
from pathlib import Path
import app as app_module

class ShiftPlannerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        app_module.DATA_FILE = Path(self.temp_dir.name) / "shifts.json"
        app_module.app.config.update(TESTING=True, SECRET_KEY="test")
        self.client = app_module.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hotel Reception Shift Planner", response.data)

    def test_add_valid_shift(self):
        response = self.client.post("/", data={"employee":"Maria Silva", "day":"Monday", "shift_type":"Morning"}, follow_redirects=True)
        self.assertIn(b"Shift added successfully", response.data)
        records = json.loads(app_module.DATA_FILE.read_text())
        self.assertEqual(len(records), 1)

    def test_empty_employee_is_rejected(self):
        response = self.client.post("/", data={"employee":"", "day":"Monday", "shift_type":"Morning"}, follow_redirects=True)
        self.assertIn(b"Please enter an employee name", response.data)

    def test_duplicate_is_rejected(self):
        data = {"employee":"Maria Silva", "day":"Monday", "shift_type":"Morning"}
        self.client.post("/", data=data)
        response = self.client.post("/", data=data, follow_redirects=True)
        self.assertIn(b"already has the selected shift", response.data)

if __name__ == "__main__":
    unittest.main()
