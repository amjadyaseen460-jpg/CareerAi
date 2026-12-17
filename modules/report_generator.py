from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def make_report(analysis, score, ats, suggestions, jobs=None):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    story = [Paragraph("CareerAI — Resume Analysis Report", styles["Title"]),
             Spacer(1, 12), Paragraph(f"Candidate: {analysis['name']}", styles["Normal"]),
             Paragraph(f"Resume score: {score['score']}/100", styles["Heading2"]),
             Paragraph("Score breakdown", styles["Heading3"])]
    data = [["Category", "Points"]] + [[k, str(v)] for k, v in score["breakdown"].items()]
    table = Table(data, hAlign="LEFT")
    table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#18243a")),
                               ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                               ("GRID",(0,0),(-1,-1),0.4,colors.grey),
                               ("PADDING",(0,0),(-1,-1),6)]))
    story += [table, Spacer(1, 10), Paragraph("Detected skills", styles["Heading2"])]
    for group, skills in analysis["skills"].items():
        story.append(Paragraph(f"<b>{group}:</b> {', '.join(skills)}", styles["BodyText"]))
    story += [Paragraph("ATS checks", styles["Heading2"])]
    for item in ats["flags"]: story.append(Paragraph("• " + item, styles["BodyText"]))
    story += [Paragraph("Improvement suggestions", styles["Heading2"])]
    for item in suggestions: story.append(Paragraph("• " + item, styles["BodyText"]))
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
