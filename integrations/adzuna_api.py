import requests
from config.settings import ADZUNA_APP_ID, ADZUNA_APP_KEY

def search_jobs(query="python", country="pk", limit=20):
    if not ADZUNA_APP_ID or not ADZUNA_APP_KEY:
        return [], "Adzuna not configured. Add ADZUNA_APP_ID and ADZUNA_APP_KEY to .env."
    try:
        url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/1"
        r = requests.get(url, params={"app_id": ADZUNA_APP_ID, "app_key": ADZUNA_APP_KEY,
                                      "what": query, "results_per_page": limit}, timeout=12)
        r.raise_for_status()
        data = r.json()
        jobs = []
        for item in data.get("results", []):
            jobs.append({"title": item.get("title", "Untitled"), "company": item.get("company", {}).get("display_name", "Not listed"),
                         "location": item.get("location", {}).get("display_name", "Not listed"),
                         "job_type": item.get("contract_type") or "Not specified",
                         "salary": item.get("salary_min") and f"{item.get('salary_min')} - {item.get('salary_max')}" or "Not listed",
                         "description": item.get("description", "")[:1200], "required_skills": [],
                         "source": "Adzuna", "url": item.get("redirect_url", "")})
        return jobs, None
    except Exception as exc:
        return [], f"Adzuna source unavailable: {exc}"
