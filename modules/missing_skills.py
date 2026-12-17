def compare_skills(candidate_skills: list, required_skills: list) -> dict:
    have = {x.lower() for x in candidate_skills}
    required = list(dict.fromkeys(x.lower() for x in required_skills))
    matched = [x for x in required if x in have]
    missing = [x for x in required if x not in have]
    return {"matched": matched, "missing": missing,
            "match": round(100 * len(matched) / len(required)) if required else 0}
