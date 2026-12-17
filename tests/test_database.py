import tempfile
from database import db

def test_db_functions(tmp_path, monkeypatch):
    monkeypatch.setattr(db, 'DB_PATH', tmp_path/'test.db')
    monkeypatch.setattr(db, 'DATA_DIR', tmp_path)
    db.init_db()
    job={'title':'Dev','company':'Co','location':'Remote','url':'https://example.com/1','source':'test'}
    jid=db.save_job(job)
    db.update_status(jid,'Applied','sent')
    assert db.list_applications()[0]['status']=='Applied'
