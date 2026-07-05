from gemini_client import ask_gemini


def detect_tool(user_input):

    prompt = f"""
You are an AI Router.

Your job is to choose ONE tool.

Available tools:

analyze_cv
job_match
cover_letter
interview
skill_gap
roadmap
chat

Rules:

Return ONLY one word.

User request:

{user_input}
"""

    tool = ask_gemini(prompt).strip().lower()

    valid_tools = [
        "analyze_cv",
        "job_match",
        "cover_letter",
        "interview",
        "skill_gap",
        "roadmap",
        "chat"
    ]

    if tool not in valid_tools:
        return "chat"

    return tool