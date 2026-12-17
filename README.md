# CareerAI — AI-Powered Resume Analyzer & Smart Job Recommendation System

CareerAI is a student-friendly Python/Streamlit project. It extracts text from PDF/DOCX resumes, detects a curated set of skills, calculates a transparent heuristic score, performs basic ATS readability checks, compares skills with a job's required skills, searches supported job APIs, saves jobs, tracks applications, and creates PDF reports.

## Start (Windows)
1. Install Python 3.11 or 3.12 and enable **Add Python to PATH**.
2. Extract the `CareerAI` folder.
3. Double-click **run.bat**. The first launch creates `.venv` and installs dependencies; internet is required for this first setup.
4. Your browser opens Streamlit at the local address shown in the launcher window.

## Features
- PDF and DOCX extraction with empty/corrupt/encrypted file handling.
- Rule-based candidate/contact/section extraction and skill categorization.
- Explainable resume score and basic ATS checks.
- Himalayas remote job source; optional Adzuna and JSearch API integrations.
- Pakistan public search links for Rozee.pk, Mustakbil, LinkedIn Jobs, and Indeed Pakistan. These are search links, not scraped/live listings.
- Skills comparison, job saving, application status tracking in SQLite.
- Downloadable PDF analysis report.
- Local fallback; no paid AI key is required.

## Optional API configuration
Copy `.env.example` to `.env` and add credentials you obtain from the provider:
- Adzuna: `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`
- JSearch/RapidAPI: `JSEARCH_API_KEY`

Himalayas is queried without a key. APIs can change or rate-limit requests; CareerAI reports source errors instead of fabricating results. No source's availability is guaranteed.

## How to use
1. Open **Upload & Analyze**, select a PDF/DOCX, and click **Analyze resume**.
2. Review **My Skills**, **Resume Improvement**, and **ATS Checker**.
3. Open **Recommended Jobs**, enter a target role, select region, and search.
4. Save relevant listings. Open **My Applications** to update their status and notes.
5. Open **Reports & Privacy** to download a PDF or delete saved analysis history.

## Scoring and limitations
The score is a transparent heuristic for classroom demonstration, not an employer's ATS score and not a guarantee of employment. Skills are detected from a curated keyword list; job descriptions do not always expose structured required skills, so some match scores may be zero/low until required skills are entered manually. Name extraction is best-effort. The app does not claim that local rule-based analysis is an external AI model.

## Data and privacy
Uploaded file bytes are processed in memory and are not saved by default. Extracted analysis fields and skills are stored in `data/careerai.db`. Use the delete control in Reports & Privacy to clear analysis history. Saved jobs and application tracking remain until you remove the database file.

## Troubleshooting
- Python not found: install Python 3.11/3.12, select Add to PATH, then double-click `run.bat`.
- First launch dependency install fails: check internet and retry.
- Scanned PDF: text extraction cannot read image-only scans; use a text-based PDF or DOCX.
- Job source error: provider may be unavailable, changed its API, or require credentials. Use the displayed public search links.
- If the browser does not open, copy the `http://localhost:8501` address printed in the launcher terminal into your browser.

## Project structure
`app.py`, `config/`, `modules/`, `integrations/`, `database/`, `ui/`, `tests/`, `data/`, `uploads/`, `reports/`, `logs/`, `run.bat`.
# CareerAi
