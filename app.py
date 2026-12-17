import json
import streamlit as st
from config.settings import MAX_UPLOAD_MB
from database.db import init_db, save_analysis, save_job, list_jobs, update_status, list_applications, delete_resume_data
from modules.resume_parser import extract_text
from modules.resume_analyzer import analyze_resume
from modules.resume_scorer import score_resume
from modules.ats_checker import check_ats
from modules.skills_detector import flatten_skills
from modules.resume_improver import suggestions
from modules.report_generator import make_report
from modules.job_matcher import match_job
from integrations.himalayas_api import search_jobs as remote_search
from integrations.adzuna_api import search_jobs as adzuna_search
from integrations.jsearch_api import search_jobs as jsearch_search
from integrations.pakistan_jobs import public_search_links
from ui.styles import apply_styles

st.set_page_config(page_title="CareerAI", page_icon="🧭", layout="wide")
init_db()
apply_styles(st)
if "resume" not in st.session_state: st.session_state.resume = None
if "jobs" not in st.session_state: st.session_state.jobs = []
if "source_messages" not in st.session_state: st.session_state.source_messages = []

st.sidebar.title("🧭 CareerAI")
st.sidebar.caption("Resume intelligence • Job discovery")
page = st.sidebar.radio("Navigation", ["Dashboard","Upload & Analyze","My Skills","Recommended Jobs","Missing Skills","Resume Improvement","ATS Checker","My Applications","Reports & Privacy"])
st.sidebar.divider()
st.sidebar.caption("Local analysis works without paid AI keys.")

def current():
    return st.session_state.resume

def need_resume():
    if not current():
        st.info("Upload a PDF or DOCX resume in **Upload & Analyze** to unlock this section.")
        return False
    return True

def render_job(job, idx):
    with st.container(border=True):
        st.subheader(job["title"])
        st.write(f"**{job['company']}** · {job['location']} · {job.get('source','Source not listed')}")
        if "match" in job:
            st.progress(job["match"]/100, text=f"Skills compatibility: {job['match']}%")
            st.caption("This is a skills comparison, not a probability of being hired.")
        st.write((job.get("description") or "No description supplied by source.")[:500])
        st.caption("Required skills detected from source: " + (", ".join(job.get("required_skills", [])) or "Not reliably extracted"))
        col1, col2 = st.columns([1,4])
        with col1:
            if st.button("Save job", key=f"save_{idx}"):
                save_job(job); st.success("Job saved to your tracker.")
        with col2:
            st.markdown(f"[Open original listing]({job['url']})")

st.markdown('<div class="hero"><h1>CareerAI</h1><p>Understand your resume. Discover relevant opportunities. Plan your next move.</p></div>', unsafe_allow_html=True)

if page == "Dashboard":
    r = current()
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.metric("Latest resume score", f"{r['score']['score']}/100" if r else "—")
    with c2: st.metric("Detected skills", len(flatten_skills(r["analysis"]["skills"])) if r else 0)
    with c3: st.metric("Jobs discovered", len(st.session_state.jobs))
    with c4: st.metric("Saved jobs", len(list_jobs()))
    st.subheader("Getting started")
    st.write("1. Upload your resume.  2. Review your skills and score.  3. Search Pakistan or remote jobs.  4. Save listings and track applications.")
    if r:
        st.success("A resume is loaded in this session.")
        st.progress(r["score"]["score"]/100, text=f"Resume score: {r['score']['score']}/100")
    else:
        st.info("No resume analyzed in this session yet.")

elif page == "Upload & Analyze":
    st.subheader("Upload your resume")
    upload = st.file_uploader("Choose a PDF or DOCX file (maximum 10 MB)", type=["pdf","docx"])
    if upload:
        if upload.size > MAX_UPLOAD_MB * 1024 * 1024:
            st.error(f"File is larger than {MAX_UPLOAD_MB} MB.")
        elif st.button("Analyze resume", type="primary"):
            try:
                content = upload.getvalue()
                text = extract_text(upload.name, content)
                analysis = analyze_resume(text)
                score = score_resume(text, analysis)
                ats = check_ats(text, analysis)
                improvement = suggestions(analysis, score)
                analysis_id = save_analysis(upload.name, analysis["name"], score["score"], analysis["skills"], analysis)
                st.session_state.resume = {"filename":upload.name,"text":text,"analysis":analysis,"score":score,"ats":ats,"suggestions":improvement,"analysis_id":analysis_id}
                st.success("Resume analyzed and saved locally.")
            except Exception as e:
                st.error(str(e))
    if current():
        r=current()
        st.metric("Resume score", f"{r['score']['score']}/100")
        st.write(f"**Candidate:** {r['analysis']['name']} · **Email:** {r['analysis']['email']}")
        st.write(f"**Words extracted:** {r['analysis']['word_count']}")
        st.subheader("Score breakdown")
        st.dataframe([{"Category":k,"Points":v} for k,v in r["score"]["breakdown"].items()], use_container_width=True, hide_index=True)

elif page == "My Skills":
    if need_resume():
        groups=current()["analysis"]["skills"]
        if not groups: st.warning("No known skills were confidently detected. Review the resume's skills section.")
        for category, skills in groups.items():
            st.markdown(f"**{category}**")
            st.write(" · ".join(f"`{x}`" for x in skills))

elif page == "Recommended Jobs":
    if need_resume():
        query = st.text_input("Target role / search keywords", value=" ".join(flatten_skills(current()["analysis"]["skills"])[:3]) or "Python developer")
        region = st.radio("Job region", ["International remote","Pakistan"], horizontal=True)
        if st.button("Search genuine job sources", type="primary"):
            found, messages = [], []
            if region == "International remote":
                jobs, err = remote_search(query)
                found += jobs
                if err: messages.append(err)
            else:
                jobs, err = adzuna_search(query, "pk")
                found += jobs
                if err: messages.append(err)
                jobs2, err2 = jsearch_search(query, "Pakistan")
                found += jobs2
                if err2: messages.append(err2)
            skills = flatten_skills(current()["analysis"]["skills"])
            matched = [match_job(skills, j) for j in found]
            matched.sort(key=lambda x:x["match"], reverse=True)
            st.session_state.jobs = matched
            st.session_state.source_messages = messages
        for message in st.session_state.source_messages: st.warning(message)
        if region == "Pakistan":
            st.caption("Public search links are provided as a fallback; these links open the job sites and are not scraped listings.")
            for item in public_search_links(query): st.markdown(f"- [{item['name']}]({item['url']})")
        if st.session_state.jobs:
            for i, job in enumerate(st.session_state.jobs): render_job(job,i)
        elif st.session_state.source_messages:
            st.info("No verified listings were returned by configured sources. Use the public search links above.")

elif page == "Missing Skills":
    if need_resume():
        target = st.text_input("Paste job-required skills, separated by commas", placeholder="Python, Django, SQL, REST API")
        if target:
            from modules.missing_skills import compare_skills
            result=compare_skills(flatten_skills(current()["analysis"]["skills"]), [x.strip() for x in target.split(",") if x.strip()])
            st.metric("Skills match", f"{result['match']}%")
            st.write("**You have:** " + (", ".join(result["matched"]) or "None matched"))
            st.write("**Skills to develop:** " + (", ".join(result["missing"]) or "No missing skills in this list"))

elif page == "Resume Improvement":
    if need_resume():
        st.subheader("Truthful improvement suggestions")
        for item in current()["suggestions"]: st.write("• " + item)
        st.caption("CareerAI does not invent qualifications or achievements.")

elif page == "ATS Checker":
    if need_resume():
        st.metric("Text readability", current()["ats"]["readability"])
        for flag in current()["ats"]["flags"]: st.write("• " + flag)
        st.info(current()["ats"]["note"])

elif page == "My Applications":
    st.subheader("Saved jobs and application tracker")
    records=list_applications()
    if records:
        for item in records:
            with st.container(border=True):
                st.write(f"**{item['title']}** — {item['company']} · {item['location']}")
                st.markdown(f"[Original listing]({item['url']})")
                col1,col2=st.columns([1,2])
                with col1:
                    status=st.selectbox("Status",["Saved","Applied","Under Review","Interview","Rejected","Selected"],index=["Saved","Applied","Under Review","Interview","Rejected","Selected"].index(item["status"]),key=f"status_{item['id']}")
                with col2:
                    notes=st.text_input("Notes",value=item["notes"],key=f"notes_{item['id']}")
                if st.button("Update tracking",key=f"update_{item['id']}"):
                    update_status(item["id"],status,notes); st.success("Tracker updated. Refresh the page to see latest status.")
    else: st.info("No saved jobs yet. Save a job from Recommended Jobs.")

elif page == "Reports & Privacy":
    if need_resume():
        r=current()
        pdf=make_report(r["analysis"],r["score"],r["ats"],r["suggestions"],st.session_state.jobs)
        st.download_button("Download resume analysis PDF",pdf,file_name="CareerAI_Resume_Report.pdf",mime="application/pdf")
    st.divider()
    st.subheader("Privacy controls")
    st.write("Resume text is analyzed locally in this application session. The database stores extracted summary fields and skills, not the uploaded file itself.")
    if st.button("Delete saved resume analysis history", type="secondary"):
        delete_resume_data(); st.session_state.resume=None; st.success("Saved analysis history deleted.")
