# CareerAI — Class Presentation & Viva Guide

## 1. What is CareerAI?
CareerAI is a resume analyzer and job recommendation application. A user uploads a PDF or DOCX resume. The system extracts readable text, detects skills, checks common resume sections, gives a rule-based score, and helps compare a candidate's skills with job requirements.

## 2. Problem statement
Job seekers often do not know whether their resume clearly presents their skills or which skills are missing for a target job. Searching many job websites manually also takes time. CareerAI brings basic resume review, skill comparison, job discovery links, and application tracking into one dashboard.

## 3. Main objectives
- Read PDF and DOCX resumes.
- Extract contact information and common resume sections.
- Detect skills from a curated keyword dictionary.
- Give a transparent resume score out of 100.
- Perform basic ATS-readability checks.
- Compare candidate skills with required job skills.
- Search remote listings through the Himalayas endpoint and optional configured job APIs.
- Provide Pakistan job-site search links when direct APIs are not configured.
- Save jobs and track application status in SQLite.
- Generate a downloadable PDF report.

## 4. Technology used
- **Python:** Main programming language.
- **Streamlit:** Builds the web dashboard.
- **pypdf:** Reads text from PDF files.
- **python-docx:** Reads DOCX files.
- **Regular expressions:** Detect email, phone, and text patterns.
- **SQLite:** Stores analysis summaries, saved jobs, and application status.
- **Requests:** Calls external job APIs.
- **ReportLab:** Creates PDF reports.

## 5. How the application works
1. User uploads a resume.
2. `resume_parser.py` extracts text from the file.
3. `resume_analyzer.py` detects contact details and standard resume sections.
4. `skills_detector.py` searches the text for known skill keywords.
5. `resume_scorer.py` calculates points using visible checks.
6. `ats_checker.py` checks basic readability and headings.
7. Job integrations retrieve available job listings or show public search links.
8. `job_matcher.py` compares detected skills with skills supplied by a job source.
9. SQLite saves analysis summaries and saved job records.
10. `report_generator.py` creates the downloadable PDF report.

## 6. Important project files
- `app.py`: Main Streamlit application and navigation.
- `modules/resume_parser.py`: PDF/DOCX text extraction.
- `modules/skills_detector.py`: Skill categories and detection.
- `modules/resume_scorer.py`: Resume score calculation.
- `modules/ats_checker.py`: Basic ATS checks.
- `modules/job_matcher.py`: Candidate/job skill comparison.
- `integrations/`: External job-source connections and public search links.
- `database/db.py`: SQLite tables and database operations.
- `modules/report_generator.py`: PDF report generation.
- `run.bat`: Windows one-click launcher.

## 7. How to demonstrate it in class
1. Double-click `run.bat` and wait for the browser to open.
2. Open **Upload & Analyze** and select a text-based PDF or DOCX resume.
3. Click **Analyze resume**.
4. Show the resume score and its category breakdown.
5. Open **My Skills** and show detected skill groups.
6. Open **ATS Checker** and explain the warnings.
7. Open **Missing Skills** and enter sample requirements such as `Python, Django, SQL`.
8. Open **Recommended Jobs** and run a search. Explain that API results depend on provider availability and credentials; Pakistan public links open the original job websites.
9. Save a listing if one is returned, then show **My Applications**.
10. Download the report from **Reports & Privacy**.

## 8. Sample viva questions and simple answers

**Q: What is the purpose of CareerAI?**  
A: It analyzes a resume, detects skills, checks basic resume quality, and helps users discover jobs that may match their skills.

**Q: Why did you use Python?**  
A: Python has libraries for document processing, data analysis, API requests, and PDF generation.

**Q: What is Streamlit?**  
A: Streamlit is a Python framework used to build interactive web applications without writing a separate frontend.

**Q: Why is SQLite used?**  
A: SQLite stores data in a local database file. It is lightweight and does not require a separate database server.

**Q: How are skills detected?**  
A: The program checks resume text against a predefined dictionary of technical and soft-skill keywords.

**Q: How is the resume score calculated?**  
A: It awards points for items such as contact email, skills, education, experience, projects, summary, certifications, and readable text.

**Q: What is ATS?**  
A: ATS means Applicant Tracking System. Employers use it to organize and screen job applications. Our checker only checks basic resume readability and structure.

**Q: How does job matching work?**  
A: It compares the candidate's detected skills with the required skills available for a job and calculates the percentage of matched skills.

**Q: Is the score a guarantee of getting a job?**  
A: No. It is only a guidance score based on rules. It cannot predict hiring decisions.

**Q: Is this a real AI model?**  
A: This version uses local rule-based text processing and keyword matching. It does not pretend that an external generative AI model was used. Advanced semantic AI can be added later.

## 9. Be honest about current limitations
- Skill detection uses a curated keyword list; it may miss synonyms or new technologies.
- The score and ATS checks are heuristic, not official employer assessments.
- Some job providers require API credentials. The app reports unavailable sources and does not invent listings.
- Job descriptions may not provide structured required skills, so some skill-match values can be incomplete.
- Scanned image-only PDFs need OCR, which is not included in this version.
