from modules.skills_detector import detect_skills, flatten_skills

def test_detect_python_django():
    skills=flatten_skills(detect_skills('I use Python and Django with SQL.'))
    assert 'python' in skills and 'django' in skills and 'sql' in skills
