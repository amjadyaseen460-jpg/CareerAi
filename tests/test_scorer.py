from modules.resume_scorer import score_resume

def test_score_bounds():
    a={'sections':{'Education':True,'Experience':False,'Projects':True,'Summary':True,'Certifications':False},'skills':{'x':['python']},'email':'a@b.com','word_count':200}
    s=score_resume('x',a)
    assert 0 <= s['score'] <= 100
