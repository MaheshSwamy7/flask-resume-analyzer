from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------- FILE READER ----------
def read_file(filename):
    with open(filename, "r") as file:
        return file.read()


# ---------- TEXT MATCH SCORE ----------
def calculate_match_score(resume_text, job_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_text])
    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(similarity * 100, 2)


# ---------- SKILL EXTRACTION ----------
def extract_skills(text):
    skills_db = [
        "python", "java", "sql", "aws", "docker", "linux",
        "git", "flask", "django", "machine learning",
        "data analysis", "cloud", "kubernetes"
    ]

    text = text.lower()
    found_skills = set()

    for skill in skills_db:
        if skill in text:
            found_skills.add(skill)

    return found_skills


# ---------- SKILL MATCH (ATS STYLE) ----------
def calculate_skill_match(resume_skills, job_skills):
    if not job_skills:
        return 0

    matched = resume_skills.intersection(job_skills)
    return round((len(matched) / len(job_skills)) * 100, 2)


# ---------- MAIN FUNCTION ----------
def main():
    resume = read_file("resume.txt")
    job = read_file("job_description.txt")

    text_match_score = calculate_match_score(resume, job)

    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)

    skill_match_score = calculate_skill_match(resume_skills, job_skills)
    missing_skills = job_skills - resume_skills

    print("\n📄 Resume Analyzer Result")
    print("-" * 40)
    print(f"Overall Text Match Score : {text_match_score}%")
    print(f"Skill Match Score (ATS)  : {skill_match_score}%")

    print("\nResume Skills Found:")
    print(", ".join(resume_skills) if resume_skills else "None")

    print("\nJob Required Skills:")
    print(", ".join(job_skills) if job_skills else "None")

    if missing_skills:
        print("\nMissing Skills:")
        for skill in missing_skills:
            print("-", skill)
    else:
        print("\nNo missing skills found!")


# ---------- PROGRAM START ----------
if __name__ == "__main__":
    main()

