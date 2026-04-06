from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-in-production"

WORKOUT_PLANS = [
    {"name": "Starter Strength", "duration": "4 weeks", "focus": "Full-body basics"},
    {"name": "Fat Burn Circuit", "duration": "6 weeks", "focus": "Cardio + HIIT"},
    {"name": "Muscle Build Split", "duration": "8 weeks", "focus": "Upper/Lower split"},
]

NUTRITION_GUIDES = [
    {"title": "High Protein Plate", "target": "Muscle gain", "kcal": "2400/day"},
    {"title": "Lean Cut Meal Plan", "target": "Fat loss", "kcal": "1800/day"},
    {"title": "Balanced Wellness", "target": "General health", "kcal": "2100/day"},
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/workouts")
def workouts():
    return render_template("workouts.html", plans=WORKOUT_PLANS)


@app.route("/nutrition")
def nutrition():
    return render_template("nutrition.html", guides=NUTRITION_GUIDES)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill out all fields.", "danger")
            return render_template("contact.html")

        flash("Your message was sent successfully.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.errorhandler(404)
def not_found(error):  # type: ignore[no-untyped-def]
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)