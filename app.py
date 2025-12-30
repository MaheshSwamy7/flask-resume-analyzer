from flask import Flask, render_template, request
from analyzer_logic import (
    calculate_match_score,
    extract_skills,
    calculate_skill_match
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        resume_file = request.files["resume"]
        job_file = request.files["job"]

        resume_text = resume_file.read().decode("utf-8")
        job_text = job_file.read().decode("utf-8")

        text_score = calculate_match_score(resume_text, job_text)

        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_text)

        skill_score = calculate_skill_match(resume_skills, job_skills)
        missing_skills = job_skills - resume_skills

        return render_template(
            "index.html",
            text_score=text_score,
            skill_score=skill_score,
            resume_skills=resume_skills,
            job_skills=job_skills,
            missing_skills=missing_skills
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True, port=8000)

