def score_resume(text: str, analysis: dict) -> dict:
    sections = analysis["sections"]
    skills_n = sum(len(v) for v in analysis["skills"].values())
    checks = {
        "Contact information": 15 if analysis["email"] != "Not found" else 0,
        "Skills evidence": min(20, skills_n * 2),
        "Education section": 15 if sections["Education"] else 0,
        "Experience section": 15 if sections["Experience"] else 0,
        "Projects section": 10 if sections["Projects"] else 0,
        "Professional summary": 10 if sections["Summary"] else 0,
        "Certifications section": 5 if sections["Certifications"] else 0,
        "Readable content": 10 if analysis["word_count"] >= 120 else (5 if analysis["word_count"] >= 50 else 0),
    }
    total = min(100, sum(checks.values()))
    strengths, weaknesses = [], []
    if skills_n >= 5: strengths.append("A range of recognizable skills is listed.")
    if sections["Projects"]: strengths.append("A projects section is present.")
    if analysis["email"] != "Not found": strengths.append("Contact email is present.")
    if not sections["Summary"]: weaknesses.append("Add a concise professional summary.")
    if not sections["Experience"]: weaknesses.append("Add relevant experience, internships, or clearly labelled academic experience.")
    if not sections["Projects"]: weaknesses.append("Include 2–3 relevant projects with your own contributions.")
    if skills_n < 5: weaknesses.append("Add specific tools and skills you can confidently demonstrate.")
    if analysis["email"] == "Not found": weaknesses.append("Add a professional email address.")
    return {"score": total, "breakdown": checks, "strengths": strengths, "weaknesses": weaknesses}
