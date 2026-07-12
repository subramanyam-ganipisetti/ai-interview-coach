from datetime import datetime


def generate_report(name, score, skills):

    report = f"""
AI INTERVIEW REPORT

Candidate : {name}

Date : {datetime.now().strftime("%d-%m-%Y")}

Overall Score : {score}/10

Detected Skills

"""

    for skill in skills:
        report += f"\n• {skill}"

    return report