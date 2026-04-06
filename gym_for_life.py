from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-in-production"

WORKOUT_MOVES = [
    {
        "name": "Push-up",
        "desc": "A versatile exercise that works the chest, shoulders, and triceps. Adjust hand placement to target different muscle groups.",
        "target": "Chest / Triceps",
        "icon": "fa-person-arrow-up-from-line",
    },
    {
        "name": "Bicycle Crunch",
        "desc": "Targets your upper abs and obliques while improving stability and coordination.",
        "target": "Abs / Obliques",
        "icon": "fa-person-biking",
    },
    {
        "name": "Squat",
        "desc": "Uses major muscles in your legs, back, and abdominals. Great for overall lower-body strength.",
        "target": "Quads / Glutes",
        "icon": "fa-person-arrow-down-to-line",
    },
    {
        "name": "Deadlift",
        "desc": "A compound movement that strengthens the entire posterior chain including hamstrings, glutes, and lower back.",
        "target": "Hamstrings / Back",
        "icon": "fa-weight-hanging",
    },
    {
        "name": "Pull-up",
        "desc": "The king of bodyweight exercises for building upper body pulling strength, targeting lats and biceps.",
        "target": "Back / Biceps",
        "icon": "fa-child-reaching",
    },
    {
        "name": "Lunge",
        "desc": "Unilateral leg exercise that improves balance, coordination, and quad development.",
        "target": "Quads / Glutes",
        "icon": "fa-person-walking",
    },
    {
        "name": "Bench Press",
        "desc": "The classic chest builder. Press the barbell upward for maximum pectoral activation.",
        "target": "Chest / Triceps",
        "icon": "fa-bed-pulse",
    },
    {
        "name": "Shoulder Press",
        "desc": "Overhead pressing movement that builds strong deltoids and improves upper body stability.",
        "target": "Shoulders / Triceps",
        "icon": "fa-arrows-up-to-line",
    },
]

TARGET_MUSCLES = ["Chest", "Shoulders", "Core", "Quads", "Hamstrings", "Back", "Glutes", "Biceps", "Triceps"]

NUTRITION_GROUPS = [
    {"group": "Protein", "foods": ["Chicken", "Beef", "Salmon", "Eggs", "Tofu", "Tuna", "Yogart"]},
    {"group": "Carbs", "foods": ["Rice", "Potato", "Pasta", "Oatmeal", "Fruits", "Sweet Potato"]},
    {"group": "Fat", "foods": ["Avocado", "Chia Seeds", "Nuts", "Dark Chocolate", "Peanut Butter", "Olive Oil"]},
]


def query_matches(text: str, q: str) -> bool:
    return q in text.lower()


@app.route("/")
def home():
    return render_template("index.html", active_page="home")


@app.route("/search")
def search():
    q_raw = request.args.get("q", "")
    q = q_raw.strip().lower()
    if not q:
        return redirect(url_for("home"))

    workout_hits = [
        move
        for move in WORKOUT_MOVES
        if query_matches(move["name"], q) or query_matches(move["desc"], q) or query_matches(move["target"], q)
    ]

    nutrition_hits = []
    for group in NUTRITION_GROUPS:
        matched_foods = [food for food in group["foods"] if query_matches(food, q)]
        if query_matches(group["group"], q) or matched_foods:
            nutrition_hits.append({"group": group["group"], "foods": matched_foods or group["foods"]})

    return render_template(
        "search_results.html",
        active_page="search",
        q=q_raw,
        workout_hits=workout_hits,
        nutrition_hits=nutrition_hits,
    )


@app.route("/workouts")
def workouts():
    q_raw = request.args.get("q", "")
    q = q_raw.strip().lower()
    moves = WORKOUT_MOVES
    targets = TARGET_MUSCLES
    if q:
        moves = [
            move
            for move in WORKOUT_MOVES
            if query_matches(move["name"], q) or query_matches(move["desc"], q) or query_matches(move["target"], q)
        ]
        targets = [muscle for muscle in TARGET_MUSCLES if query_matches(muscle, q)] or TARGET_MUSCLES

    return render_template(
        "workouts.html",
        active_page="workouts",
        moves=moves,
        targets=targets,
        q=q_raw,
    )


@app.route("/nutrition")
def nutrition():
    q_raw = request.args.get("q", "")
    q = q_raw.strip().lower()
    groups = NUTRITION_GROUPS
    if q:
        filtered = []
        for item in NUTRITION_GROUPS:
            foods = [food for food in item["foods"] if query_matches(food, q)]
            if query_matches(item["group"], q) or foods:
                filtered.append({"group": item["group"], "foods": foods or item["foods"]})
        groups = filtered

    return render_template("nutrition.html", active_page="nutrition", groups=groups, q=q_raw)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill out all fields.", "danger")
            return render_template("contact.html", active_page="contact")

        flash("Your message was sent successfully.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html", active_page="contact")


@app.route("/login")
def login():
    return render_template("login.html", active_page="login")


@app.route("/register")
def register():
    return render_template("register.html", active_page="register")


@app.errorhandler(404)
def not_found(error):  # type: ignore[no-untyped-def]
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)