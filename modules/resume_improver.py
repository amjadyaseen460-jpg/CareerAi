def suggestions(analysis, score):
    out = []
    if not analysis["sections"]["Summary"]:
        out.append("Add a 2–3 line summary stating your target role, strongest skills, and relevant evidence.")
    if not analysis["sections"]["Projects"]:
        out.append("Add academic or personal projects. For each, explain the problem, your contribution, tools, and outcome.")
    if not analysis["sections"]["Experience"]:
        out.append("If you are a fresher, include internships, volunteer work, coursework, or academic experience without presenting them as paid employment.")
    if not analysis["skills"]:
        out.append("Add a focused skills section containing only technologies you can explain and use.")
    out.append("Use measurable outcomes where truthful; never invent numbers, clients, or achievements.")
    return out
