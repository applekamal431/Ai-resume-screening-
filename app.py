from flask import Flask, render_template, request

app = Flask(__name__)

# Job roles and required skills
JOBS = {
    "Python Developer": ["python", "django", "flask", "api"],
    "Data Analyst": ["data", "pandas", "numpy", "excel"],
    "Web Developer": ["html", "css", "javascript", "react"]
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        resume = request.files["resume"]

        # ✅ FIXED LINE (Unicode error solved)
        text = resume.read().decode("utf-8", errors="ignore").lower()

        scores = {}
        for job, skills in JOBS.items():
            scores[job] = sum(skill in text for skill in skills)

        # Sort jobs by best match
        result = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
