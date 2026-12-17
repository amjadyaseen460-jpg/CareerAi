from .missing_skills import compare_skills

def match_job(candidate_skills, job):
    required = job.get("required_skills", [])
    result = compare_skills(candidate_skills, required)
    return {**job, **result}
