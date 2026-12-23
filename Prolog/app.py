"""
MUST Faculty of IT — Student Expert Guide System
Flask Backend
AI 303 – Knowledge Representation – Spring 2026

Requirements:
    pip install flask flask-cors pyswip

Run:
    python app.py
    Then open index.html (or serve on http://localhost:5000)
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os, subprocess, re, json

app = Flask(__name__)
CORS(app)   # allow frontend to call from any origin

KB_PATH = os.path.join(os.path.dirname(__file__), "knowledge_base.pl")

# ── Prolog helper ────────────────────────────────────────────────────────────
def run_prolog(query: str) -> str:
    """
    Run a Prolog query against knowledge_base.pl via SWI-Prolog subprocess.
    Returns raw stdout string.
    """
    goal = (
        f"consult('{KB_PATH}'), "
        f"({query} -> true ; true), halt."
    )
    result = subprocess.run(
        ["swipl", "-g", goal, "-t", "halt"],
        capture_output=True, text=True, timeout=10
    )
    return result.stdout.strip()


def prolog_query_list(query: str) -> list:
    """
    Run a findall-style query and parse the printed list.
    Query should print a Prolog list, e.g.: write(Result), nl
    Returns Python list of strings.
    """
    output = run_prolog(query)
    # Strip Prolog list brackets and split
    output = output.strip("[]").replace("'", "")
    if not output:
        return []
    return [x.strip() for x in output.split(",") if x.strip()]


# ── Routes ───────────────────────────────────────────────────────────────────




@app.route("/")
def index():
    return send_from_directory(os.path.dirname(__file__), "index.html")


@app.route("/recommend", methods=["POST"])
def recommend():
    """
    POST /recommend
    Body: { "answers": { "interest": "mathematics_logic", "activity": "training_ai_model", ... } }
    Returns: recommended program, scores, description, careers
    """
    data = request.get_json()
    answers = data.get("answers", {})

    # Build Prolog answers list
    prolog_pairs = ", ".join(
        f"({attr}, {val})" for attr, val in answers.items()
    )
    prolog_list = f"[{prolog_pairs}]"

    query = (
        f"recommend({prolog_list}, Best, BestScore, AI, CS, IS), "
        f"write(Best), write('|'), write(BestScore), write('|'), "
        f"write(AI), write('|'), write(CS), write('|'), write(IS), nl."
    )

    output = run_prolog(query)

    if not output or "|" not in output:
        return jsonify({"error": "Prolog inference failed", "detail": output}), 500

    parts = output.strip().split("|")
    best_prog = parts[0]
    best_score = int(parts[1])
    score_ai   = int(parts[2])
    score_cs   = int(parts[3])
    score_is   = int(parts[4])

    total = score_ai + score_cs + score_is or 1
    pct_ai = round(score_ai / total * 100)
    pct_cs = round(score_cs / total * 100)
    pct_is = round(score_is / total * 100)

    # Get careers for best program
    career_query = (
        f"careers_for({best_prog}, Careers), write(Careers), nl."
    )
    careers = prolog_query_list(career_query)

    descriptions = {
        "ai": "You think analytically and love solving complex problems with data and logic. "
              "The AI program will develop your skills in machine learning, neural networks, "
              "and intelligent system design.",
        "cs": "You love building things and thinking systematically about software. "
              "The CS program will give you deep technical skills to become a top-tier engineer "
              "in software, networking, or cybersecurity.",
        "is": "You balance technical skills with business thinking. The IS program equips you "
              "to lead digital transformation and build impactful enterprise solutions like ERP, "
              "BI, and decision support systems.",
    }

    prog_names = {"ai": "Artificial Intelligence", "cs": "Computer Science", "is": "Information Systems"}

    return jsonify({
        "recommendation": prog_names.get(best_prog, best_prog),
        "program_code":   best_prog,
        "best_score":     best_score,
        "scores": {
            "ai": {"score": score_ai, "percent": pct_ai},
            "cs": {"score": score_cs, "percent": pct_cs},
            "is": {"score": score_is, "percent": pct_is},
        },
        "description": descriptions.get(best_prog, ""),
        "careers": careers,
    })


@app.route("/programs", methods=["GET"])
def programs():
    """GET /programs — return all programs with courses and careers."""
    result = {}
    for code in ["ai", "cs", "is"]:
        # Get courses per year
        courses_by_year = {}
        for year in [1, 2, 3, 4]:
            q = f"courses_for({code}, {year}, C), write(C), nl."
            courses_by_year[year] = prolog_query_list(q)

        # Get careers
        cq = f"careers_for({code}, C), write(C), nl."
        careers = prolog_query_list(cq)

        # Get name
        nq = f"program_name({code}, N), write(N), nl."
        name = run_prolog(nq)

        result[code] = {
            "name":    name,
            "courses": courses_by_year,
            "careers": careers,
        }
    return jsonify(result)


@app.route("/courses", methods=["GET"])
def courses():
    """GET /courses?program=ai&year=2 — return courses for a specific program/year."""
    prog = request.args.get("program", "ai")
    year = request.args.get("year", "1")
    q = f"courses_for({prog}, {year}, C), write(C), nl."
    course_list = prolog_query_list(q)
    return jsonify({"program": prog, "year": int(year), "courses": course_list})


@app.route("/careers", methods=["GET"])
def careers():
    """GET /careers?program=cs — return careers for a program."""
    prog = request.args.get("program", "ai")
    q = f"careers_for({prog}, C), write(C), nl."
    career_list = prolog_query_list(q)
    return jsonify({"program": prog, "careers": career_list})


@app.route("/chat", methods=["POST"])
def chat():
    """
    POST /chat
    Body: { "message": "...", "history": [...] }
    Calls Claude API and returns AI response.
    Note: Set ANTHROPIC_API_KEY environment variable.
    """
    import urllib.request
    import urllib.error

    data = request.get_json()
    user_msg = data.get("message", "")
    history  = data.get("history", [])

    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if not api_key:
        return jsonify({"error": "ANTHROPIC_API_KEY not set"}), 500

    system_prompt = (
        "You are an expert academic advisor for the Faculty of Information Technology at "
        "Misr University for Science and Technology (MUST). You help new students understand "
        "the three programs: Artificial Intelligence (AI), Computer Science (CS), and "
        "Information Systems (IS). Answer in the same language the student uses (Arabic or English). "
        "Keep answers concise and helpful, under 120 words."
    )

    messages = history + [{"role": "user", "content": user_msg}]

    payload = json.dumps({
        "model":      "claude-sonnet-4-20250514",
        "max_tokens": 300,
        "system":     system_prompt,
        "messages":   messages,
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={
            "Content-Type":      "application/json",
            "x-api-key":         api_key,
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            resp_data = json.loads(resp.read().decode("utf-8"))
            reply = resp_data["content"][0]["text"]
            return jsonify({"reply": reply})
    except urllib.error.HTTPError as e:
        return jsonify({"error": str(e), "detail": e.read().decode()}), 502


# ── Run ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 55)
    print("  MUST Expert System — Flask + Prolog Backend")
    print("  http://localhost:5000")
    print("=" * 55)
    app.run(debug=True, host="0.0.0.0", port=5000)
