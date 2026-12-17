import re
from .skills_detector import detect_skills

def _first(pattern, text):
    m = re.search(pattern, text, re.I)
    return m.group(0).strip() if m else "Not found"

def analyze_resume(text: str) -> dict:
    email = _first(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", text)
    phone = _first(r"(?:\+?\d[\d\s().-]{7,}\d)", text)
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    name = "Not confidently detected"
    for line in lines[:8]:
        if len(line.split()) in (2, 3, 4) and not re.search(r"@|https?://|resume|curriculum|phone|\d{4}", line, re.I):
            name = line[:80]
            break
    sections = {}
    patterns = {
        "Education": r"(?im)^(education|academic background|qualification)s?\s*$",
        "Experience": r"(?im)^(work experience|experience|employment history|professional experience)\s*$",
        "Projects": r"(?im)^(projects|personal projects|academic projects)\s*$",
        "Certifications": r"(?im)^(certifications|certificates|licenses)\s*$",
        "Summary": r"(?im)^(summary|professional summary|profile|objective)\s*$",
    }
    for label, pat in patterns.items():
        sections[label] = bool(re.search(pat, text))
    return {
        "name": name, "email": email, "phone": phone,
        "skills": detect_skills(text), "sections": sections,
        "word_count": len(re.findall(r"\b\w+\b", text)),
        "education_terms": [x for x in ["bachelor", "BS", "master", "intermediate", "university", "college"] if x.lower() in text.lower()],
        "experience_years": _first(r"\b\d+\+?\s+years?\b", text),
    }
