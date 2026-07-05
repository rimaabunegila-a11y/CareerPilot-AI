import streamlit as st

from agent import CareerPilotAgent
from pdf_reader import ResumeReader

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)

agent = CareerPilotAgent()

st.title("🚀 CareerPilot AI")
st.caption("Your Intelligent Career Assistant")

# ===========================
# Sidebar
# ===========================

with st.sidebar:

    st.header("Resume")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx", "txt"]
    )

    job_description = st.text_area(
        "Job Description",
        height=180
    )

    st.divider()

    analyze = st.button("📄 Analyze Resume", use_container_width=True)

    match = st.button("🎯 Job Match", use_container_width=True)

    cover = st.button("✉ Cover Letter", use_container_width=True)

    interview = st.button("🎤 Interview Coach", use_container_width=True)

    skills = st.button("📊 Analyze Skills", use_container_width=True)

    roadmap = st.button("🗺 Career Roadmap", use_container_width=True)

# ===========================
# Chat
# ===========================

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask CareerPilot...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = agent.handle_request(prompt)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        })

# ===========================
# Resume Text
# ===========================

resume_text = None

if uploaded_file:

    resume_text = ResumeReader.read(uploaded_file)

# ===========================
# Analyze Resume
# ===========================

if analyze:

    if resume_text is None:

        st.warning("Please upload your resume.")

    else:

        with st.spinner("Analyzing..."):

            result = agent.analyze_resume(resume_text)

        st.success("Done")

        st.markdown(result)

# ===========================
# Job Match
# ===========================

if match:

    if resume_text is None:

        st.warning("Please upload your resume.")

    elif job_description.strip() == "":

        st.warning("Paste the Job Description.")

    else:

        with st.spinner("Matching..."):

            result = agent.match_job(
                resume_text,
                job_description
            )

        st.success("Done")

        st.markdown(result)

# ===========================
# Cover Letter
# ===========================

if cover:

    if resume_text is None:

        st.warning("Please upload your resume.")

    elif job_description.strip() == "":

        st.warning("Paste the Job Description.")

    else:

        with st.spinner("Writing..."):

            result = agent.cover_letter(
                resume_text,
                job_description
            )

        st.success("Done")

        st.markdown(result)

# ===========================
# Interview
# ===========================

if interview:

    with st.spinner("Preparing Interview Questions..."):

        result = agent.ask(
            "Generate professional interview questions based on the user's resume."
        )

    st.markdown(result)

# ===========================
# Skills
# ===========================

if skills:

    with st.spinner("Analyzing Skills..."):

        result = agent.ask(
            "Analyze the user's skills and identify missing skills."
        )

    st.markdown(result)

# ===========================
# Career Roadmap
# ===========================

if roadmap:

    with st.spinner("Creating Roadmap..."):

        result = agent.ask(
            "Create a detailed six-month career roadmap."
        )

    st.markdown(result)

st.divider()

st.caption("CareerPilot AI • Google Gemini • Multi-Agent Version")