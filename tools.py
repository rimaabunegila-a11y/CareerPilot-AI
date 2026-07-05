def analyze_cv(resume):

    return f"""
You are an expert career coach.

Analyze the following resume.

Give:

1. Overall score (/10)
2. Strengths
3. Weaknesses
4. Missing skills
5. Suggestions for improvement

Resume:

{resume}
"""


def job_match(resume, job):

    return f"""
Compare this resume with the following job description.

Provide:

1. Match percentage
2. Matching skills
3. Missing skills
4. Recommendations

Resume:

{resume}

Job Description:

{job}
"""


def generate_cover_letter(resume, job):

    return f"""
Write a professional cover letter.

Resume:

{resume}

Job Description:

{job}

The cover letter should be professional, concise, and tailored to the job.
"""


def interview_questions(resume):

    return f"""
Based on this resume,

Generate:

- 10 interview questions
- A model answer for each question

Resume:

{resume}
"""


def skill_gap_analysis(resume):

    return f"""
Analyze this resume.

Identify:

- Technical skills
- Soft skills
- Missing skills
- Most important skills to learn next
- Learning priority

Resume:

{resume}
"""


def career_roadmap(resume):

    return f"""
You are an experienced career mentor.

Create a career roadmap for the following candidate.

Include:

Year 1
Year 2
Year 3

Recommended certifications.

Recommended projects.

Recommended technologies.

Resume:

{resume}
"""