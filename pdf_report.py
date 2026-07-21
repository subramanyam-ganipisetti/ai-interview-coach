from fpdf import FPDF
from datetime import datetime


class InterviewReport(FPDF):

    def header(self):
        self.set_font("Arial", "B", 18)
        self.cell(0, 12, "AI Interview Coach Report", new_x="LMARGIN", new_y="NEXT", align="C")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(
            0,
            10,
            f"Generated on {datetime.now().strftime('%d-%m-%Y %H:%M')} | Page {self.page_no()}",
            align="C"
        )


def add_section_title(pdf, title):
    pdf.ln(3)
    pdf.set_font("Arial", "B", 14)
    pdf.set_text_color(30, 30, 30)
    pdf.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")


def add_bullets(pdf, items):

    if not items:
        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 8, "N/A", new_x="LMARGIN", new_y="NEXT")
        return

    if isinstance(items, str):
        items = [items]

    pdf.set_font("Arial", "", 12)

    for item in items:

        pdf.set_x(pdf.l_margin)

        pdf.multi_cell(
            180,
            8,
            f"- {str(item)}"
        )


def create_report(name, profession, evaluation):

    pdf = InterviewReport()

    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.add_page()

    pdf.set_font("Arial", "", 12)

    # ---------------- Candidate Details ----------------

    add_section_title(pdf, "Candidate Details")

    pdf.cell(
        0,
        8,
        f"Candidate Name : {name}",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.cell(
        0,
        8,
        f"Profession : {profession}",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.cell(
        0,
        8,
        f"Interview Date : {datetime.now().strftime('%d-%m-%Y')}",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    # ---------------- Scores ----------------

    add_section_title(pdf, "Performance Summary")

    pdf.set_font("Arial", "", 12)

    pdf.cell(
        0,
        8,
        f"Overall Score : {evaluation.get('overall_score',0)}/10",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.cell(
        0,
        8,
        f"Technical Score : {evaluation.get('technical_score',0)}/10",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.cell(
        0,
        8,
        f"Communication Score : {evaluation.get('communication_score',0)}/10",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    # ---------------- Strengths ----------------

    add_section_title(pdf, "Strengths")

    add_bullets(
        pdf,
        evaluation.get("strengths", [])
    )

    # ---------------- Weaknesses ----------------

    add_section_title(pdf, "Areas To Improve")

    add_bullets(
        pdf,
        evaluation.get("weaknesses", [])
    )

    # ---------------- Feedback ----------------

    add_section_title(pdf, "AI Feedback")

    pdf.set_font("Arial", "", 12)

    feedback = str(
        evaluation.get(
            "feedback",
            "No feedback available."
        )
    )

    pdf.set_x(pdf.l_margin)

    pdf.multi_cell(
        180,
        8,
        feedback
    )

    # ---------------- Improvement Tips ----------------

    add_section_title(pdf, "Improvement Tips")

    add_bullets(
        pdf,
        evaluation.get(
            "improvement_tips",
            []
        )
    )

    # ---------------- Final Message ----------------

    add_section_title(pdf, "Final Recommendation")

    pdf.set_font("Arial", "I", 12)

    pdf.set_x(pdf.l_margin)

    pdf.multi_cell(
        180,
        8,
        str(
            evaluation.get(
                "final_message",
                "Keep practicing regularly."
            )
        )
    )

    file_name = "AI_Interview_Report.pdf"

    pdf.output(file_name)

    return file_name