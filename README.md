# Hotel Reception Shift Planner

A simple Flask prototype for assigning hotel reception employees to morning, evening and night shifts.

## Main features
- Add an employee shift for a selected day
- View the weekly schedule
- Remove an incorrect shift
- Validate empty names and duplicate assignments
- Store data in a small JSON file

## How to run
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create a virtual environment: `python -m venv .venv`
4. Activate it. On Windows: `.venv\Scripts\activate`
5. Install the dependency: `pip install -r requirements.txt`
6. Start the app: `python app.py`
7. Open `http://127.0.0.1:5000` in a browser.

## Run the tests
`python -m unittest test_app.py`

## File structure
- `app.py`: Flask routes, validation and JSON storage
- `templates/index.html`: user interface
- `static/style.css`: styling
- `static/script.js`: character counter
- `data/shifts.json`: sample persistent data
- `test_app.py`: basic automated tests

## Limitations
This is a student prototype. It has no login, employee availability, automatic rota generation or advanced conflict detection.
