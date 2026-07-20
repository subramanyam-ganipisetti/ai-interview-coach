import streamlit as st
import os
from pdf_report import create_report
# ---------------- CUSTOM MODULES ---------------- #
from ai_evaluator import evaluate_interview
from skills import extract_skills
from ai_question_generator import generate_questions
from gemini_evaluator import evaluate_answer
from interview import calculate_result, performance_message

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CSS ---------------- #

if os.path.exists("style.css"):
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# ---------------- SESSION STATE ---------------- #
if "evaluation" not in st.session_state:
    st.session_state.evaluation = {}

default_session = {

    "candidate_name": "",

    "resume_uploaded": False,

    "resume_text": "",

    "detected_skills": [],

    "profession": "",

    "experience": "",

    "questions": [],

    "scores": [],

    "answers": [],

    "last_resume": "",

    "current_question": 0,

    "interview_completed": False

}

for key, value in default_session.items():

    if key not in st.session_state:

        st.session_state[key] = value

# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.markdown(
        """
<div style="
background:linear-gradient(135deg,#2563eb,#1e3a8a);
padding:25px;
border-radius:18px;
text-align:center;
">

<h1 style="color:white;">
🤖 AI Interview Coach
</h1>

<p style="color:#dbeafe;">
Practice Smarter<br>
Crack Interviews Faster
</p>

</div>
""",
        unsafe_allow_html=True
    )

    st.write("")

    st.header("👤 Candidate")

    st.session_state.candidate_name = st.text_input(
        "Enter Your Name",
        value=st.session_state.candidate_name
    )

    uploaded_resume = st.file_uploader(
        "📄 Upload Resume",
        type=["pdf"]
    )

    if uploaded_resume is not None:

        st.session_state.resume_uploaded = True

    st.divider()

    st.subheader("Interview Details")

    st.write(
        f"**Candidate :** "
        f"{st.session_state.candidate_name if st.session_state.candidate_name else 'Guest'}"
    )

    st.write(
        f"**Resume :** "
        f"{'✅ Uploaded' if st.session_state.resume_uploaded else '❌ Waiting'}"
    )

    st.write(
        f"**Questions :** "
        f"{len(st.session_state.questions)}"
    )

# ---------------- HEADER ---------------- #

st.title("🤖 AI Interview Coach")

st.caption(
    "AI Powered Technical Interview Practice Platform"
)

st.divider()

# ---------------- DASHBOARD ---------------- #

st.subheader("📊 Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Candidate",
        st.session_state.candidate_name
        if st.session_state.candidate_name
        else "Guest"
    )

with col2:

    st.metric(
        "Resume",
        "Uploaded"
        if st.session_state.resume_uploaded
        else "Waiting"
    )

with col3:

    st.metric(
        "Questions",
        len(st.session_state.questions)
    )

with col4:

    status = "Completed" if st.session_state.interview_completed else (
        "In Progress" if len(st.session_state.questions) > 0 else "Ready"
    )

    st.metric(
        "Status",
        status
    )

st.divider()

# ---------------- HOME SCREEN ---------------- #

if not st.session_state.resume_uploaded:

    st.info("👈 Upload your resume from the sidebar to start the interview.")

    st.markdown(
        """
### 🚀 Features

- 📄 Resume Based Interview
- 🤖 AI Generated Questions
- 🧠 Llama 3.3 Evaluation
- ⭐ Instant Feedback
- 📊 Performance Analysis
- 🏆 Overall Interview Score

---

Upload your resume to begin.
"""
    )

    st.stop()
    # ---------------- RESUME PROCESSING ---------------- #

if st.session_state.resume_uploaded:

    resume_text, detected_skills = extract_skills(uploaded_resume)

    st.session_state.resume_text = resume_text
    st.session_state.detected_skills = detected_skills


    # Generate questions only for new resume

    if st.session_state.last_resume != uploaded_resume.name:


        st.session_state.last_resume = uploaded_resume.name


        with st.spinner("🤖 AI is analyzing your resume..."):


            ai_result = generate_questions(resume_text)


        st.session_state.profession = (
            ai_result.get(
                "profession",
                "Unknown"
            )
        )


        st.session_state.experience = (
            ai_result.get(
                "experience",
                "Unknown"
            )
        )


        st.session_state.questions = (
            ai_result.get(
                "questions",
                []
            )
        )


        st.session_state.scores = []
        # ---------------- AI ANALYSIS STATUS ----------------

        st.markdown(
"""
<div class="ai-status-card">

<h3>
🤖 AI Assistant
</h3>

<div class="status-line">
✅ Resume uploaded and processed
</div>

<div class="status-line">
✅ Resume content extracted
</div>

<div class="status-line">
✅ Skills identified
</div>

<div class="status-line">
✅ Interview questions generated
</div>


<div class="ready-message">

🚀 Ready for AI Interview

</div>


</div>
""",
unsafe_allow_html=True
)

        st.session_state.answers = []

        st.session_state.current_question = 0

        st.session_state.interview_completed = False



    # ---------------- PROFILE ---------------- #

    st.success(
        "✅ Resume uploaded successfully"
    )


    st.markdown(
        "## 👨‍💼 Candidate Profile"
    )


    c1, c2 = st.columns(2)


    with c1:

        st.info(
            f"""
            **Profession**

            {st.session_state.profession}
            """
        )


    with c2:

        st.info(
            f"""
            **Experience Level**

            {st.session_state.experience}
            """
        )



    # ---------------- RESUME PREVIEW ---------------- #

    with st.expander(
        "📄 Resume Preview"
    ):

        st.write(
            resume_text[:2000]
        )



    # ---------------- SKILLS ---------------- #

    st.markdown(
        "## 🛠 Skills Detected"
    )


    if len(detected_skills)==0:

        st.warning(
            "No skills detected"
        )

    else:

        skill_columns = st.columns(3)


        for index, skill in enumerate(detected_skills):

            skill_columns[
                index % 3
            ].success(
                skill
            )



    st.divider()
    # ---------------- AI INTERVIEW SECTION ---------------- #

if len(st.session_state.questions) > 0:


    st.markdown(
        "## 🎤 AI Technical Interview"
    )

    st.write(
        "Answer each question carefully. AI will evaluate your complete interview."
    )


    total_questions = len(
        st.session_state.questions
    )


    current_index = st.session_state.current_question



    # Progress

    progress = (
        current_index / total_questions
        if current_index < total_questions
        else 1
    )


    st.progress(progress)


    st.info(
    f"Question {current_index + 1} / {total_questions}"
)

    # ---------------- CURRENT QUESTION ---------------- #

    if current_index < total_questions:


        question = st.session_state.questions[
            current_index
        ]


        st.markdown(
            f"""
<div style="
background:#1e293b;
padding:25px;
border-radius:15px;
border-left:5px solid #2563eb;
">

<h3 style="color:white;">
🎯 Question {current_index + 1}
</h3>

<p style="
color:#dbeafe;
font-size:18px;
">

{question}

</p>

</div>
""",
            unsafe_allow_html=True
        )



        answer = st.text_area(
            "✍️ Your Answer",
            height=220,
            key=f"current_answer_{current_index}"
        )



        col1, col2 = st.columns(2)



        with col1:


            if st.button(
                "➡️ Save Answer",
                use_container_width=True
            ):


                if answer.strip()=="":


                    st.warning(
                        "Please enter your answer"
                    )


                else:


                    # store answer

                    if len(st.session_state.answers) <= current_index:


                        st.session_state.answers.append(
                            answer
                        )

                    else:


                        st.session_state.answers[
                            current_index
                        ] = answer



                    st.session_state.current_question += 1


                    st.rerun()



        with col2:


            if st.button(
                "⏭ Skip Question",
                use_container_width=True
            ):


                if len(st.session_state.answers) <= current_index:


                    st.session_state.answers.append(
                        "Not Answered"
                    )


                st.session_state.current_question += 1


                st.rerun()



    else:


        st.success(
            "🎉 All questions answered!"
        )


        st.markdown(
            """
### Ready for AI Evaluation 🚀

Click below to analyze your complete interview.
"""
        )


if st.button(
        "🤖 Submit Interview For AI Evaluation",
        use_container_width=True
):

    with st.spinner(
        "🤖 AI is analyzing your complete interview..."
    ):

        evaluation = evaluate_interview(
            st.session_state.questions,
            st.session_state.answers
        )


        st.session_state.evaluation = evaluation

        st.session_state.interview_completed = True

        st.rerun()
            # ---------------- AI PERFORMANCE DASHBOARD ---------------- #

if (
    st.session_state.get("interview_completed", False)
    and st.session_state.get("evaluation", {})
):

    result = st.session_state.evaluation


    st.divider()


    st.header(
        "🏆 AI Interview Performance Dashboard"
    )


    # ---------------- SCORE CARDS ---------------- #

    col1, col2, col3 = st.columns(3)



    with col1:

        overall = result.get(
            "overall_score",
            0
        )

        st.metric(
            "⭐ Overall Score",
            f"{overall}/10"
        )



    with col2:

        technical = result.get(
            "technical_score",
            0
        )

        st.metric(
            "💻 Technical Score",
            f"{technical}/10"
        )



    with col3:

        communication = result.get(
            "communication_score",
            0
        )

        st.metric(
            "🗣 Communication",
            f"{communication}/10"
        )



    st.divider()



    # ---------------- SCORE VISUAL ---------------- #

    st.subheader(
        "📊 Performance Analysis"
    )


    st.write(
        "Overall Performance"
    )


    st.progress(
        overall / 10
    )



    # ---------------- GRADE ---------------- #

    if overall >= 9:

        grade = "A+ 🏆 Excellent"

    elif overall >= 8:

        grade = "A ⭐ Very Good"

    elif overall >= 7:

        grade = "B 👍 Good"

    elif overall >= 5:

        grade = "C 🙂 Average"

    else:

        grade = "Needs Improvement 📚"



    st.success(
        f"Performance Grade : {grade}"
    )



    # ---------------- STRENGTHS ---------------- #

    st.divider()


    col1, col2 = st.columns(2)



    with col1:


        st.subheader(
            "✅ Your Strengths"
        )


        strengths = result.get(
            "strengths",
            []
        )


        if strengths:


            for item in strengths:

                st.success(
                    f"✓ {item}"
                )


        else:

            st.info(
                "No strengths detected"
            )




    # ---------------- WEAKNESSES ---------------- #


    with col2:


        st.subheader(
            "📚 Areas To Improve"
        )


        weaknesses = result.get(
            "weaknesses",
            []
        )


        if weaknesses:


            for item in weaknesses:

                st.warning(
                    f"• {item}"
                )


        else:

            st.info(
                "No improvement areas"
            )



    st.divider()



    # ---------------- AI FEEDBACK ---------------- #

    st.subheader(
        "🤖 AI Interviewer Feedback"
    )


    feedback = result.get(
        "feedback",
        ""
    )


    st.info(
        feedback
    )



    # ---------------- IMPROVEMENTS ---------------- #

    st.subheader(
        "🚀 Improvement Suggestions"
    )


    tips = result.get(
        "improvement_tips",
        []
    )


    for tip in tips:

        st.write(
            f"👉 {tip}"
        )



    st.divider()



    # ---------------- FINAL MESSAGE ---------------- #

    st.subheader(
        "🎯 Final AI Recommendation"
    )


    final_message = result.get(
        "final_message",
        ""
    )


    st.success(
        final_message
    )
    # ---------------- PDF REPORT ---------------- #

st.divider()

st.subheader(
    "📄 Download Interview Report"
)


if st.button(
    "📥 Generate PDF Report",
    use_container_width=True
):


    file = create_report(

        st.session_state.candidate_name,

        st.session_state.profession,

        st.session_state.evaluation

    )


    with open(
        file,
        "rb"
    ) as pdf_file:


        st.download_button(

            label="⬇️ Download Report",

            data=pdf_file,

            file_name=file,

            mime="application/pdf",

            use_container_width=True

        )



    # ---------------- RESTART ---------------- #

    st.divider()


    if st.button(
        "🔄 Start New Interview",
        use_container_width=True
    ):


        for key in list(
            st.session_state.keys()
        ):

            del st.session_state[key]


        st.rerun()