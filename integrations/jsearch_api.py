import requests
from config.settings import JSEARCH_API_KEY

def search_jobs(query="python", location="Pakistan", limit=20):
    if not JSEARCH_API_KEY:
        return [], "JSearch not configured. Add JSEARCH_API_KEY to .env."
    try:
        r = requests.get("https://jsearch.p.rapidapi.com/search",
            headers={"X-RapidAPI-Key": JSEARCH_API_KEY, "X-RapidAPI-Host": "jsearch.p.rapidapi.com"},
            params={"query": f"{query} jobs in {location}", "page": "1", "num_pages": "1"}, timeout=12)
        r.raise_for_status()
        jobs = []
        for x in r.json().get("data", [])[:limit]:
            url = x.get("job_apply_link") or x.get("job_google_link")
            if not url: continue
            jobs.append({"title": x.get("job_title", "Untitled"), "company": x.get("employer_name", "Not listed"),
                "location": x.get("job_city") or x.get("job_country") or location,
                "job_type": x.get("job employment_type") or "Not specified",
                "salary": "Not listed", "description": (x.get("job_description") or "")[:1200],
                "required_skills": [], "source": "JSearch", "url": url})
        return jobs, None
    except Exception as exc:
        return [], f"JSearch source unavailable: {exc}"
