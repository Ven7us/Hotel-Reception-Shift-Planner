# Hotel Reception Shift Planner | Group 8

Business Programming, Option D. A simple web application for managing hotel reception shift assignments.

## What it does
- Add an employee to a morning, evening or night shift on a selected date.
- See all assignments ordered by date and shift.
- Edit or remove an existing assignment.
- Keep assignments after closing and reopening the application (SQLite database).
- Prevent exact duplicate employee/date/shift entries and reject invalid input.

## Start the application (Windows)
1. Install Python 3.10 or newer from python.org. During installation, select **Add Python to PATH**.
2. Extract the project ZIP. Open Command Prompt in this folder.
3. Run `py -m venv .venv`.
4. Run `.venv\Scripts\activate`.
5. Run `pip install -r requirements.txt`.
6. Run `python app.py`.
7. Open `http://127.0.0.1:5000` in a browser.
8. To stop, press Ctrl+C in the terminal.

On macOS/Linux, use `python3 -m venv .venv`, `source .venv/bin/activate`, then the same pip and run commands (or `python3 app.py`).

## Run tests
With the environment active, run `python -m unittest -v test_app.py`.

## Main files
- `app.py`: Flask routes, validation and database operations.
- `templates/index.html`: form and schedule.
- `templates/edit.html`: edit form.
- `static/style.css`: page styling.
- `test_app.py`: seven automated checks.
- `planning/`: backlog, sprint plan and board setup.
- `docs/`: report, run guide, team guide and video plan.

## Storage
The application creates `shifts.db` in the project folder when first run. It uses one table named `assignments`. The file is excluded from Git so each person has a separate local schedule. For a fresh demo, stop the application and delete `shifts.db`.

## Scope and limitations
This is a local student application for one reception team. It does not create an optimal rota, check working-time rules, manage leave or provide login. A manager is responsible for reviewing coverage and shift assignments. It is not intended for real hotel operations without further development.
