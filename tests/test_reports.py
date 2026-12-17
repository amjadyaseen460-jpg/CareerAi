from modules.report_generator import make_report

def test_pdf_report():
    a={'name':'Test','skills':{}}
    s={'score':50,'breakdown':{'x':50}}
    ats={'flags':['ok']}
    pdf=make_report(a,s,ats,['Improve'])
    assert pdf.startswith(b'%PDF')
