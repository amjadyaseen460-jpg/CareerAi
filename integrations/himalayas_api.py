import requests

URL = "https://himalayas.app/jobs/api/search"

def search_jobs(query="python", limit=20):
    try:
        response = requests.get(URL, params={"q": query}, timeout=12,
                                headers={"User-Agent": "CareerAI student project"})
        response.raise_for_status()
        data = response.json()
        items = data if isinstance(data, list) else data.get("jobs", data.get("results", []))
        jobs = []
        for item in items[:limit]:
            title = item.get("title") or item.get("name")
            company = item.get("companyName") or item.get("company") or "Company not listed"
            link = item.get("applicationLink") or item.get("url") or item.get("application_url")
            if not title or not link:
                continue
            desc = item.get("description") or item.get("excerpt") or ""
            jobs.append({"title": title, "company": company,
                         "location": item.get("location") or "Remote",
                         "job_type": item.get("employmentType") or "Not specified",
                         "salary": item.get("salary") or "Not listed",
                         "description": desc[:1200], "required_skills": [],
                         "source": "Himalayas", "url": link})
        return jobs, None
    except Exception as exc:
        return [], f"Himalayas source unavailable: {exc}"
