from urllib.parse import quote_plus

def public_search_links(query):
    q = quote_plus(query)
    return [
        {"name": "Rozee.pk", "url": f"https://www.rozee.pk/job/jsearch/q/{q}"},
        {"name": "Mustakbil", "url": f"https://www.mustakbil.com/jobs?keywords={q}"},
        {"name": "LinkedIn Jobs", "url": f"https://www.linkedin.com/jobs/search/?keywords={q}&location=Pakistan"},
        {"name": "Indeed Pakistan", "url": f"https://pk.indeed.com/jobs?q={q}"},
    ]
