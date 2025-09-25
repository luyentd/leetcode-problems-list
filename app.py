from flask import Flask, render_template, jsonify, request
import csv

app = Flask(__name__)

# Load problems từ CSV
def load_problems():
    problems = []
    with open("problem.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            problems.append({
                "id": row["id"].strip(),
                "title": row["title"].strip(),
                "percentage": float(row["percentage"]),
                "level": row["level"].strip()
            })
    return problems

problems_data = load_problems()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/problems")
def api_problems():
    level = request.args.get("level", "All")
    sort = request.args.get("sort", "None")
    ids = request.args.get("ids", "").strip()
    page = int(request.args.get("page", 1))
    per_page = 50

    filtered = problems_data

    # Filter theo level
    if level != "All":
        if level == "Medium":
            filtered = [p for p in filtered if p["level"] in ["Med.", "Medium"]]
        else:
            filtered = [p for p in filtered if p["level"].lower() == level.lower()]

    # Filter theo danh sách ID
    if ids:
        id_list = [x.strip() for x in ids.split(",") if x.strip()]
        filtered = [p for p in filtered if p["id"] in id_list]

    # Sort theo percentage
    if sort == "Ascending":
        filtered = sorted(filtered, key=lambda x: x["percentage"])
    elif sort == "Descending":
        filtered = sorted(filtered, key=lambda x: -x["percentage"])

    total = len(filtered)
    total_pages = max((total + per_page - 1) // per_page, 1)

    start = (page - 1) * per_page
    end = start + per_page
    page_items = filtered[start:end]

    return jsonify({
        "total": total,
        "page": page,
        "total_pages": total_pages,
        "items": page_items
    })

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Railway cấp PORT
    app.run(host="0.0.0.0", port=port, debug=False)
