from modules.job_matcher import match_job

def test_matcher():
    r=match_job(['python','sql'],{'title':'Dev','required_skills':['Python','Django'],'url':'https://example.com'})
    assert r['match']==50 and r['matched']==['python'] and r['missing']==['django']
