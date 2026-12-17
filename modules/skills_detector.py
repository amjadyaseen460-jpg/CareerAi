import re

SKILL_GROUPS = {
    "Programming Languages": ["python", "java", "javascript", "typescript", "c++", "c#", "php", "sql", "r"],
    "Frontend Technologies": ["html", "css", "react", "next.js", "bootstrap", "tailwind", "mui"],
    "Backend Technologies": ["django", "flask", "fastapi", "node.js", "express", "rest api", "drf"],
    "Databases": ["sqlite", "mysql", "postgresql", "mongodb", "redis", "firebase"],
    "Data Science & AI": ["machine learning", "deep learning", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "nlp", "data analysis", "artificial intelligence"],
    "Cloud & DevOps": ["aws", "azure", "gcp", "docker", "kubernetes", "git", "github", "linux", "ci/cd"],
    "Tools": ["vs code", "jupyter", "postman", "figma", "power bi", "excel", "n8n"],
    "Soft Skills": ["communication", "teamwork", "leadership", "problem solving", "time management", "critical thinking", "adaptability"]
}

def detect_skills(text: str) -> dict:
    lower = text.lower()
    found = {}
    for category, skills in SKILL_GROUPS.items():
        hits = []
        for skill in skills:
            pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
            if re.search(pattern, lower):
                hits.append(skill)
        if hits:
            found[category] = hits
    return found

def flatten_skills(groups: dict) -> list:
    return sorted({s.lower() for values in groups.values() for s in values})
