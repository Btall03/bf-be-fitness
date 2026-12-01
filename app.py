echo "import os, time, sqlite3
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
DB_PATH = "workouts.db"
UPLOAD_FOLDER = os.path.join("static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("CREATE TABLE IF NOT EXISTS workouts (id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT NOT NULL, intensity TEXT NOT NULL, duration INTEGER NOT NULL, calories INTEGER NOT NULL, notes TEXT, logged_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
    conn.execute("CREATE TABLE IF NOT EXISTS goals (id INTEGER PRIMARY KEY CHECK (id = 1), calorie_goal INTEGER NOT NULL DEFAULT 2500, target_weight REAL NOT NULL DEFAULT 75.0, weekly_sessions INTEGER NOT NULL DEFAULT 5)")
    conn.execute("CREATE TABLE IF NOT EXISTS physique_logs (id INTEGER PRIMARY KEY AUTOINCREMENT, image_filename TEXT NOT NULL, weight_kg REAL NOT NULL, note TEXT, logged_at TEXT NOT NULL)")
    conn.execute("INSERT OR IGNORE INTO goals (id, calorie_goal, target_weight, weekly_sessions) VALUES (1, 2500, 75.0, 5)")
    if conn.execute("SELECT COUNT(*) FROM workouts").fetchone()[0] == 0:
        conn.executemany("INSERT INTO workouts (category, intensity, duration, calories, notes) VALUES (?, ?, ?, ?, ?)", [
            ("Strength Training", "High", 60, 480, "Upper body push session — bench press PR"),
            ("HIIT", "High", 35, 420, "Sprint intervals and conditioning"),
            ("Cardio", "Moderate", 45, 390, "Steady-state 7km run"),
            ("Strength Training", "High", 65, 530, "Lower body squats and deadlifts"),
            ("Mobility & Core", "Light", 50, 360, "Dynamic stretching and core stability"),
        ])
    conn.commit()
    conn.close()

@app.route("/")
def index():
    category_filter = request.args.get("category", "All")
    conn = get_db()
    workouts = conn.execute("SELECT * FROM workouts WHERE category = ? ORDER BY id DESC", (category_filter,)).fetchall() if category_filter != "All" else conn.execute("SELECT * FROM workouts ORDER BY id DESC").fetchall()
    goals = conn.execute("SELECT * FROM goals WHERE id = 1").fetchone()
    physique_logs = conn.execute("SELECT * FROM physique_logs ORDER BY id DESC").fetchall()
    total_workouts = len(workouts)
    total_duration = sum(w["duration"] for w in workouts)
    total_calories = sum(w["calories"] for w in workouts)
    avg_duration = round(total_duration / total_workouts) if total_workouts > 0 else 0
    cal_goal = goals["calorie_goal"] if goals and goals["calorie_goal"] > 0 else 2500
    goal_pct = min(100, round((total_calories / cal_goal) * 100))
    conn.close()
    return render_template("index.html", workouts=workouts, goals=goals, physique_logs=physique_logs, category_filter=category_filter, total_workouts=total_workouts, total_duration=total_duration, total_calories=total_calories, avg_duration=avg_duration, goal_pct=goal_pct)

@app.route("/update-goal", methods=["POST"])
def update_goal():
    conn = get_db()
    conn.execute("UPDATE goals SET calorie_goal = ?, target_weight = ?, weekly_sessions = ? WHERE id = 1", (max(100, int(request.form.get("calorie_goal") or 2500)), float(request.form.get("target_weight") or 75.0), max(1, int(request.form.get("weekly_sessions") or 5))))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/upload-physique", methods=["POST"])
def upload_physique():
    photo = request.files.get("photo")
    if photo and photo.filename:
        safe_name = f"{int(time.time())}_{secure_filename(photo.filename)}"
        photo.save(os.path.join(app.config["UPLOAD_FOLDER"], safe_name))
        conn = get_db()
        conn.execute("INSERT INTO physique_logs (image_filename, weight_kg, note, logged_at) VALUES (?, ?, ?, ?)", (safe_name, float(request.form.get("weight_kg") or 76.0), request.form.get("note", "").strip(), time.strftime("%b %d, %Y")))
        conn.commit()
        conn.close()
    return redirect(url_for("index"))

@app.route("/delete-physique/<int:photo_id>", methods=["POST"])
def delete_physique(photo_id):
    conn = get_db()
    row = conn.execute("SELECT image_filename FROM physique_logs WHERE id = ?", (photo_id,)).fetchone()
    if row:
        fp = os.path.join(app.config["UPLOAD_FOLDER"], row["image_filename"])
        if os.path.exists(fp): os.remove(fp)
        conn.execute("DELETE FROM physique_logs WHERE id = ?", (photo_id,))
        conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/add", methods=["POST"])
def add_workout():
    conn = get_db()
    conn.execute("INSERT INTO workouts (category, intensity, duration, calories, notes) VALUES (?, ?, ?, ?, ?)", (request.form.get("category", "Strength Training"), request.form.get("intensity", "High"), int(request.form.get("duration") or 30), int(request.form.get("calories") or 250), request.form.get("notes", "").strip()))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/delete/<int:workout_id>", methods=["POST"])
def delete_workout(workout_id):
    conn = get_db()
    conn.execute("DELETE FROM workouts WHERE id = ?", (workout_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

init_db()
if __name__ == "__main__":
    app.run(debug=True)
