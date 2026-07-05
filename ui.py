import streamlit as st


def setup_page():
    st.set_page_config(
        page_title="CareerPilot AI",
        page_icon="🚀",
        layout="wide"
    )


def load_css():

    st.markdown("""
    <style>

    .block-container{
        padding-top:2rem;
        padding-bottom:2rem;
    }

    .toolButton button{
        width:100%;
        height:52px;
        border-radius:12px;
    }

    </style>
    """, unsafe_allow_html=True)


def sidebar():

    with st.sidebar:

        st.title("🚀 CareerPilot AI")

        uploaded_file = st.file_uploader(
            "Upload Resume",
            type=["pdf","docx","txt"]
        )

        st.divider()

        st.subheader("AI Tools")

        buttons = {
            "analyze": st.button(
                "📄 Analyze Resume",
                use_container_width=True
            ),

            "match": st.button(
                "🎯 Job Match",
                use_container_width=True
            ),

            "cover": st.button(
                "✉ Cover Letter",
                use_container_width=True
            ),

            "interview": st.button(
                "🎤 Interview Coach",
                use_container_width=True
            ),

            "skills": st.button(
                "📊 Skill Gap",
                use_container_width=True
            ),

            "roadmap": st.button(
                "🗺 Career Roadmap",
                use_container_width=True
            )
        }

    return uploaded_file, buttons


def main_area():

    st.title("🚀 CareerPilot AI")

    st.caption("Your Intelligent Career Assistant")

    st.divider()

    job_description = st.text_area(
        "Job Description",
        height=180,
        placeholder="Paste the job description here..."
    )

    st.divider()

    return job_description


def show_chat():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):

            st.markdown(msg["content"])

    return st.chat_input("Ask CareerPilot...")