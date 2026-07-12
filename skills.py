from pypdf import PdfReader

# Skills database
skill_database = [
    "Python",
    "SQL",
    "Excel",
    "Pandas",
    "Machine Learning",
    "Deep Learning",
    "Statistics",
    "Java",
    "C++",
    "DSA",
    "OOPS"
]

def extract_skills(uploaded_file):

    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

    detected_skills = []

    for skill in skill_database:
        if skill.lower() in resume_text.lower():
            detected_skills.append(skill)

    return resume_text, detected_skills