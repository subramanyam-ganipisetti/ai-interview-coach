import streamlit as st
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )
from skills import extract_skills
from questions import generate_questions
from gemini_evaluator import evaluate_answer
from interview import calculate_result, performance_message

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SESSION ----------------

if "candidate_name" not in st.session_state:
    st.session_state.candidate_name = ""

if "resume_uploaded" not in st.session_state:
    st.session_state.resume_uploaded = False

if "scores" not in st.session_state:
    st.session_state.scores = []

# ---------------- HEADER ----------------



# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("""
<div style="
background:linear-gradient(135deg,#2563eb,#1e3a8a);
padding:35px;
border-radius:20px;
text-align:center;
margin-bottom:25px;
box-shadow:0 10px 30px rgba(37,99,235,.35);
">

<h1 style="color:white;margin-bottom:10px;">
🤖 AI Interview Coach
</h1>

<h3 style="color:#dbeafe;">
Practice Smarter. Crack Interviews Faster.
</h3>

<p style="color:white;font-size:18px;">
Upload your resume, answer AI-generated questions,
and receive instant interview feedback.
</p>

</div>
""", unsafe_allow_html=True)
    st.header("📌 Candidate Details")

    candidate_name = st.text_input(
        "Enter Your Name",
        value=st.session_state.candidate_name
    )

    st.session_state.candidate_name = candidate_name

    uploaded_resume = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )

    if uploaded_resume is not None:
        st.session_state.resume_uploaded = True

# ---------------- DASHBOARD ----------------

st.markdown("## 📊 Dashboard Overview")

c1, c2, c3 = st.columns(3)


"Candidate",
candidate_name if candidate_name else "-"


with c1:
    st.metric(
        "👤 Candidate",
        candidate_name if candidate_name else "Guest"
    )

with c2:
    st.metric(
        "📄 Resume",
        "Uploaded"
        if st.session_state.resume_uploaded
        else "Waiting"
    )

with c3:
    st.metric(
        "⚡ Status",
        "Ready"
        if st.session_state.resume_uploaded
        else "Upload Resume"
    )
st.divider()

# ---------------- MAIN ----------------

if not st.session_state.resume_uploaded:

    st.info("👈 Upload your resume from the sidebar.")

else:

    resume_text, detected_skills = extract_skills(uploaded_resume)

    st.balloons()

    st.success("🎉 Resume Uploaded Successfully!")

    st.caption("Your resume has been analyzed successfully.")

    # Resume Preview

    with st.expander("📄 Resume Preview (Click to Expand)"):

        st.write(resume_text[:1500])

    # Skills

    st.markdown("## 🛠 Skills Detected from Resume")

    if len(detected_skills) == 0:

        st.warning("No skills detected.")

    else:

        cols = st.columns(3)

        for i, skill in enumerate(detected_skills):

            cols[i % 3].info(f"✅ {skill}")

    st.divider()

    # Questions

    questions = generate_questions(
        detected_skills
    )

    st.markdown("""
## 🎤 Technical Interview

Answer each question carefully.

AI will evaluate your answer and provide detailed feedback.
""")
    # ---------------- QUESTIONS ----------------

    if len(questions) == 0:

        st.warning("No interview questions available.")

    else:

        for i, question in enumerate(questions, start=1):

            st.markdown(f"""
<div style="
background:#1e293b;
padding:20px;
border-radius:15px;
border-left:5px solid #2563eb;
margin-top:20px;
margin-bottom:15px;
box-shadow:0 5px 15px rgba(37,99,235,.25);
">

<h4 style="color:white;">
🎯 Question {i}
</h4>

<p style="font-size:18px;color:#dbeafe;">
<b>{question}</b>
</p>

</div>
""", unsafe_allow_html=True)

            answer = st.text_area(
    "✍️ Type your answer here...",
    height=180,
    key=f"answer_{i}"
)

            if st.button(
                f"🚀 Evaluate Answer",
                key=f"button_{i}"
            ):
                st.write("✅ Button Clicked")
                if answer.strip() == "":

                    st.warning(
                        "⚠ Please enter your answer."
                    )

                else:
                    
                    st.write("Calling AI...")

                    with st.spinner("🤖 AI is evaluating your answer..."):
                        result = evaluate_answer(question, answer)

                    st.write(result)

                    score = result["score"]
                    strengths = result["strengths"]
                    weaknesses = result["weaknesses"]
                    feedback = result["feedback"]
                    ideal_answer = result["ideal_answer"]
                    missing_concepts = result["missing_concepts"]
                    
                    st.session_state.scores.append(score)
                    st.markdown("### ⭐ Interview Score")

                    st.progress(score/10)

                    st.metric(
                        "Overall Score",
                        f"{score}/10"
                    )

                    if score >= 8:
                        st.success(f"⭐ Excellent: {score}/10")
                    elif score >= 6:
                        st.info(f"👍 Good: {score}/10")
                    elif score >= 4:
                        st.warning(f"🙂 Average: {score}/10")
                    else:
                        st.error(f"❌ Needs Improvement: {score}/10")

                    st.markdown("### ✅ Strengths")
                    st.write(strengths)
                    st.markdown("### 📚 Areas to Improve")
                    st.write(weaknesses)

                    st.markdown("### 🤖 AI Feedback")
                    st.write(feedback)
                    st.success("📖 Ideal Answer")
                    st.write(ideal_answer)

                    st.warning("📚 Missing Concepts")

                if len(missing_concepts) == 0:
                    st.success("🎉 No missing concepts. Excellent answer!")
                else:
                 for concept in missing_concepts:
                    st.write(f"• {concept}")
                    


                

                    st.markdown("---")

# ---------------- SUMMARY ----------------

if len(st.session_state.scores) > 0:

    overall = calculate_result(st.session_state.scores)
    performance = performance_message(overall)

    st.markdown("""
# 🏆 Interview Summary

Your interview has been completed successfully.

Here's your overall performance.
""")

    st.markdown("### ⭐ Overall Performance")

    st.progress(overall / 10)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Overall Score", f"{overall:.1f}/10")

    with col2:

        if overall >= 9:
            grade = "A+ 🏆"
        elif overall >= 8:
            grade = "A ⭐"
        elif overall >= 7:
            grade = "B 👍"
        elif overall >= 6:
            grade = "C"
        else:
            grade = "Needs Practice"

        st.metric("Grade", grade)

    st.success(performance)

    st.balloons()

    st.info("""
🎉 Congratulations!

You have successfully completed your AI Interview.

Keep practicing to improve your interview confidence.
""")

    if st.button("🔄 Start New Interview"):

        st.session_state.scores = []
        st.rerun()

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;color:gray;'>
🚀 Built by Subramanyam Ganipisetti

Python • Streamlit • AI

<br><br>

© 2026 AI Interview Coach  </b>

</div>
""",
unsafe_allow_html=True
)
