from tools import (
    analyze_cv,
    job_match,
    generate_cover_letter,
    interview_questions,
    skill_gap_analysis,
    career_roadmap,
)

TOOLS = {
    "analyze_cv": {
        "name": "Resume Analyzer",
        "description": "Analyze a resume and provide professional feedback.",
        "function": analyze_cv,
    },

    "job_match": {
        "name": "Job Match Analyzer",
        "description": "Compare a resume with a job description.",
        "function": job_match,
    },

    "cover_letter": {
        "name": "Cover Letter Generator",
        "description": "Generate a professional cover letter.",
        "function": generate_cover_letter,
    },

    "interview": {
        "name": "Interview Coach",
        "description": "Generate interview questions and answers.",
        "function": interview_questions,
    },

    "skill_gap": {
        "name": "Skill Gap Analyzer",
        "description": "Analyze missing skills and learning priorities.",
        "function": skill_gap_analysis,
    },

    "roadmap": {
        "name": "Career Roadmap",
        "description": "Generate a complete career roadmap.",
        "function": career_roadmap,
    },
}


def get_tool(tool_name):
    """Return tool information by name."""
    return TOOLS.get(tool_name)