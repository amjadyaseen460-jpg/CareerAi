import sqlite3
from config.settings import DB_PATH, DATA_DIR

def connect():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            filename TEXT, candidate_name TEXT, score INTEGER, skills_json TEXT, analysis_json TEXT
        );
        CREATE TABLE IF NOT EXISTS saved_jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            title TEXT, company TEXT, location TEXT, url TEXT UNIQUE, source TEXT
        );
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT, job_id INTEGER, status TEXT DEFAULT 'Saved',
            notes TEXT, updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(job_id) REFERENCES saved_jobs(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT);
        CREATE TABLE IF NOT EXISTS analysis_history (id INTEGER PRIMARY KEY, analysis_id INTEGER, note TEXT);
        """)

def save_analysis(filename, name, score, skills_json, analysis_json):
    import json
    with connect() as c:
        c.execute("INSERT INTO analyses(filename,candidate_name,score,skills_json,analysis_json) VALUES(?,?,?,?,?)",
                  (filename, name, score, json.dumps(skills_json), json.dumps(analysis_json)))
        return c.execute("SELECT last_insert_rowid()").fetchone()[0]

def save_job(job):
    with connect() as c:
        c.execute("INSERT OR IGNORE INTO saved_jobs(title,company,location,url,source) VALUES(?,?,?,?,?)",
                  (job["title"], job["company"], job["location"], job["url"], job["source"]))
        row = c.execute("SELECT id FROM saved_jobs WHERE url=?", (job["url"],)).fetchone()
        return row["id"] if row else None

def list_jobs():
    with connect() as c:
        return [dict(r) for r in c.execute("SELECT * FROM saved_jobs ORDER BY created_at DESC")]

def update_status(job_id, status, notes=""):
    with connect() as c:
        c.execute("INSERT INTO applications(job_id,status,notes) VALUES(?,?,?)",
                  (job_id, status, notes))
        c.execute("UPDATE applications SET status=?, notes=?, updated_at=CURRENT_TIMESTAMP WHERE job_id=?",
                  (status, notes, job_id))

def list_applications():
    with connect() as c:
        return [dict(r) for r in c.execute("""SELECT s.*, COALESCE(a.status,'Saved') status,
            COALESCE(a.notes,'') notes FROM saved_jobs s LEFT JOIN applications a
            ON a.id=(SELECT MAX(id) FROM applications WHERE job_id=s.id) ORDER BY s.created_at DESC""")]

def delete_resume_data():
    with connect() as c:
        c.execute("DELETE FROM analyses")
