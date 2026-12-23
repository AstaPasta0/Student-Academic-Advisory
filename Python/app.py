"""
MUST Faculty of IT — Student Expert Guide System
Flask backend (pure Python).
AI 303 – Knowledge Representation – Fall 2027

Run:
    pip install -r requirements.txt
    python app.py
    Open http://localhost:5000
"""

import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

from knowledge import PROGRAMS, RULES

app = Flask(__name__)
CORS(app)

HERE = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def index():
    return send_from_directory(HERE, "index.html")


@app.route("/programs", methods=["GET"])
def programs():
    """All programs with name, description, careers and courses."""
    return jsonify(PROGRAMS)


@app.route("/recommend", methods=["POST"])
def recommend():
    """Body: {"answers": {"interest": "mathematics_logic", ...}}
    Returns the best-matching program with scores, description and careers."""
    answers = (request.get_json(silent=True) or {}).get("answers", {})

    scores = {"ai": 0, "cs": 0, "is": 0}
    for attr, value in answers.items():
        for prog, points in RULES.get(attr, {}).get(value, {}).items():
            scores[prog] += points

    # max() keeps the first maximum on ties: ai > cs > is (same as before)
    best = max(scores, key=scores.get)
    total = sum(scores.values()) or 1

    return jsonify({
        "recommendation": PROGRAMS[best]["name"],
        "program_code": best,
        "best_score": scores[best],
        "scores": {
            prog: {"score": s, "percent": round(s / total * 100)}
            for prog, s in scores.items()
        },
        "description": PROGRAMS[best]["description"],
        "careers": PROGRAMS[best]["careers"],
    })


if __name__ == "__main__":
    print("MUST Expert System — http://localhost:5000")
    app.run(debug=True, port=5000)
