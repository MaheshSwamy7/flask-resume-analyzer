from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(resume_text, job_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_text])
    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(similarity * 100, 2)


def extract_skills(text):
    skills_db = [
        "python", "java", "sql", "aws", "docker", "linux",
        "git", "flask", "django", "machine learning",
        "data analysis", "cloud", "kubernetes"
    ]

    text = text.lower()
    found = set()

    for skill in skills_db:
        if skill in text:
            found.add(skill)

    return found


def calculate_skill_match(resume_skills, job_skills):
    if not job_skills:
        return 0
    return round((len(resume_skills & job_skills) / len(job_skills)) * 100, 2)
