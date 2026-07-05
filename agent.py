from prompts import SYSTEM_PROMPT
from gemini_client import ask_gemini
from memory import Memory
from router import detect_tool


# =====================================================
# Resume Agent
# =====================================================

class ResumeAgent:

    def run(self, resume):

        prompt = f"""
{SYSTEM_PROMPT}

You are an expert Resume Reviewer.

Analyze the following resume.

Provide:

- Resume Score (/100)
- Strengths
- Weaknesses
- Missing Skills
- Recommendations

Resume:

{resume}
"""

        return ask_gemini(prompt)


# =====================================================
# Job Match Agent
# =====================================================

class JobAgent:

    def run(self, resume, job):

        prompt = f"""
{SYSTEM_PROMPT}

Compare this resume with the job description.

Return:

- Match Percentage
- Matching Skills
- Missing Skills
- Recommendations

Resume:

{resume}

Job Description:

{job}
"""

        return ask_gemini(prompt)


# =====================================================
# Cover Letter Agent
# =====================================================

class CoverLetterAgent:

    def run(self, resume, job):

        prompt = f"""
{SYSTEM_PROMPT}

Write a professional cover letter.

Resume:

{resume}

Job Description:

{job}
"""

        return ask_gemini(prompt)


# =====================================================
# Main CareerPilot Agent
# =====================================================

class CareerPilotAgent:

    def __init__(self):

        self.memory = Memory()

        self.resume_agent = ResumeAgent()

        self.job_agent = JobAgent()

        self.cover_agent = CoverLetterAgent()

    # ---------------------------------------------

    def ask(self, question):

        prompt = f"""
{SYSTEM_PROMPT}

User Question:

{question}
"""

        return ask_gemini(prompt)

    # ---------------------------------------------

    def analyze_resume(self, resume):

        self.memory.save_resume(resume)

        return self.resume_agent.run(resume)

    # ---------------------------------------------

    def match_job(self, resume, job):

        self.memory.save_resume(resume)

        self.memory.save_job(job)

        return self.job_agent.run(resume, job)

    # ---------------------------------------------

    def cover_letter(self, resume=None, job=None):

        if resume is None:

            resume = self.memory.get_resume()

        if job is None:

            job = self.memory.get_job()

        return self.cover_agent.run(resume, job)

    # ---------------------------------------------

    def handle_request(self, user_input):

        tool = detect_tool(user_input)

        if tool == "analyze_cv":

            return (
                "📄 Please use the **Analyze Resume** button "
                "from the sidebar."
            )

        elif tool == "job_match":

            return (
                "🎯 Please use the **Job Match** button "
                "from the sidebar."
            )

        elif tool == "cover_letter":

            return (
                "✉ Please use the **Cover Letter** button "
                "from the sidebar."
            )

        elif tool == "interview":

            return self.ask(
                "Generate interview questions based on the user's resume."
            )

        elif tool == "skills":

            return self.ask(
                "Analyze the user's skills and identify missing skills."
            )

        elif tool == "roadmap":

            return self.ask(
                "Create a six-month career roadmap for the user."
            )

        else:

            return self.ask(user_input)