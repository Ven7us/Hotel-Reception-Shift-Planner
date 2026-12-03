"""Group 8 - Hotel Reception Shift Planner. Local classroom application."""
import os
import sqlite3
from datetime import date
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'group8-local-classroom')
app.config['DATABASE'] = str(Path(__file__).with_name('shifts.db'))
SHIFTS = {'Morning': '07:00-15:00', 'Evening': '15:00-23:00', 'Night': '23:00-07:00'}


def connection():
    db = sqlite3.connect(app.config['DATABASE'])
    db.row_factory = sqlite3.Row
    return db


def initialize():
    with connection() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee TEXT NOT NULL,
            work_date TEXT NOT NULL,
            shift_type TEXT NOT NULL,
            UNIQUE(employee, work_date, shift_type))''')


def valid_form(form):
    employee = form.get('employee', '').strip()
    work_date = form.get('work_date', '').strip()
    shift_type = form.get('shift_type', '')
    if not employee or len(employee) > 50:
        return None, 'Enter an employee name (up to 50 characters).'
    try:
        date.fromisoformat(work_date)
    except ValueError:
        return None, 'Choose a valid date.'
    if shift_type not in SHIFTS:
        return None, 'Choose a valid shift.'
    return (employee, work_date, shift_type), None


@app.get('/')
def home():
    initialize()
    with connection() as db:
        assignments = db.execute('SELECT * FROM assignments ORDER BY work_date, CASE shift_type WHEN "Morning" THEN 1 WHEN "Evening" THEN 2 ELSE 3 END, employee').fetchall()
    return render_template('index.html', assignments=assignments, shifts=SHIFTS, today=date.today().isoformat())


@app.post('/add')
def add():
    values, error = valid_form(request.form)
    if error:
        flash(error, 'error')
    else:
        try:
            initialize()
            with connection() as db:
                db.execute('INSERT INTO assignments (employee, work_date, shift_type) VALUES (?, ?, ?)', values)
            flash('Shift added.', 'success')
        except sqlite3.IntegrityError:
            flash('This employee already has that shift on this date.', 'error')
    return redirect(url_for('home'))


@app.route('/edit/<int:assignment_id>', methods=['GET', 'POST'])
def edit(assignment_id):
    initialize()
    with connection() as db:
        item = db.execute('SELECT * FROM assignments WHERE id=?', (assignment_id,)).fetchone()
    if item is None:
        flash('Assignment not found.', 'error')
        return redirect(url_for('home'))
    if request.method == 'POST':
        values, error = valid_form(request.form)
        if error:
            flash(error, 'error')
        else:
            try:
                with connection() as db:
                    db.execute('UPDATE assignments SET employee=?, work_date=?, shift_type=? WHERE id=?', (*values, assignment_id))
                flash('Shift updated.', 'success')
                return redirect(url_for('home'))
            except sqlite3.IntegrityError:
                flash('This employee already has that shift on this date.', 'error')
    return render_template('edit.html', item=item, shifts=SHIFTS)


@app.post('/delete/<int:assignment_id>')
def delete(assignment_id):
    initialize()
    with connection() as db:
        db.execute('DELETE FROM assignments WHERE id=?', (assignment_id,))
    flash('Shift removed.', 'success')
    return redirect(url_for('home'))


if __name__ == '__main__':
    initialize()
    app.run(debug=False)
