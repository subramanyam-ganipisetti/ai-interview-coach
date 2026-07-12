from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(candidate_name, skills, score, performance):

    filename = "Interview_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI INTERVIEW REPORT</b>", styles["Title"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph(f"<b>Candidate:</b> {candidate_name}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Overall Score:</b> {score}/10", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Performance:</b> {performance}", styles["Normal"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Detected Skills</b>", styles["Heading2"])
    )

    for skill in skills:
        story.append(
            Paragraph(f"• {skill}", styles["Normal"])
        )

    doc.build(story)

    return filename