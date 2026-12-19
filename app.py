
from pathlib import Path

from flask import Flask, render_template, request, jsonify

from analyzer.password_checker import check_password
from analyzer.pattern_detector import detect_patterns
from analyzer.suggestions import generate_suggestions
from analyzer.common_password_detector import is_common_password

from config import Config
from database.models import db, PasswordAnalysis


# Initialize Flask application
app = Flask(__name__)
app.config.from_object(Config)


# Initialize database
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
db.init_app(app)

with app.app_context():
    db.create_all()


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# About page
@app.route("/about")
def about():
    return render_template("about.html")


# Password analysis API
@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")

    # Validate input
    if not isinstance(password, str) or not password:
        return jsonify({
            "error": "Please enter a password."
        }), 400

    # Analyze password strength
    analysis = check_password(password)

    # Detect weak patterns
    patterns = detect_patterns(password)

    # Check common passwords
    common_password = is_common_password(password)

    # Generate security suggestions
    suggestions = generate_suggestions(password, patterns)

    # Add common password warning
    if common_password:
        suggestions.insert(
            0,
            "This is a commonly used password. Choose a unique password."
        )

    # Save analysis results without storing the password
    record = PasswordAnalysis(
        score=analysis["score"],
        strength=analysis["strength"],
        common_password=common_password
    )

    db.session.add(record)
    db.session.commit()

    # Return analysis results
    return jsonify({
        "score": analysis["score"],
        "strength": analysis["strength"],
        "feedback": analysis["feedback"],
        "patterns": patterns,
        "suggestions": suggestions,
        "common_password": common_password
    })


# Analysis history page
@app.route("/history")
def history():
    records = PasswordAnalysis.query.order_by(
        PasswordAnalysis.created_at.desc()
    ).all()

    return render_template(
        "history.html",
        records=records
    )


# Run application
if __name__ == "__main__":
    app.run(debug=True)
