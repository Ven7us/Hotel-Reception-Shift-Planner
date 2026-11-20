from flask import Flask, render_template, request, redirect, url_for, flash
import json
from pathlib import Path
from datetime import date

app = Flask(__name__)
app.secret_key = "student-project-key"
DATA_FILE = Path(__file__).parent / "data" / "shifts.json"
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SHIFT_TIMES = {
    "Morning": "07:00-15:00",
    "Evening": "15:00-23:00",
    "Night": "23:00-07:00",
}


def load_shifts():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_shifts(shifts):
    DATA_FILE.parent.mkdir(exist_ok=True)
    DATA_FILE.write_text(json.dumps(shifts, indent=2), encoding="utf-8")


@app.route("/", methods=["GET", "POST"])
def index():
    shifts = load_shifts()
    if request.method == "POST":
        employee = request.form.get("employee", "").strip()
        day = request.form.get("day", "")
        shift_type = request.form.get("shift_type", "")

        if not employee:
            flash("Please enter an employee name.", "error")
        elif day not in DAYS or shift_type not in SHIFT_TIMES:
            flash("Please select a valid day and shift.", "error")
        elif any(s["employee"].lower() == employee.lower() and s["day"] == day and s["shift_type"] == shift_type for s in shifts):
            flash("This employee already has the selected shift.", "error")
        else:
            shifts.append({
                "id": max([s.get("id", 0) for s in shifts], default=0) + 1,
                "employee": employee,
                "day": day,
                "shift_type": shift_type,
                "time": SHIFT_TIMES[shift_type],
                "created": date.today().isoformat(),
            })
            save_shifts(shifts)
            flash("Shift added successfully.", "success")
            return redirect(url_for("index"))

    day_order = {day: i for i, day in enumerate(DAYS)}
    shifts = sorted(shifts, key=lambda s: (day_order.get(s["day"], 99), s["time"], s["employee"]))
    return render_template("index.html", shifts=shifts, days=DAYS, shift_times=SHIFT_TIMES)


@app.post("/delete/<int:shift_id>")
def delete_shift(shift_id):
    shifts = load_shifts()
    updated = [shift for shift in shifts if shift.get("id") != shift_id]
    if len(updated) != len(shifts):
        save_shifts(updated)
        flash("Shift removed.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
