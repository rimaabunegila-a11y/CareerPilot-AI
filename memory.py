class Memory:
    """
    Simple in-memory storage for the current session.
    """

    def __init__(self):
        self.resume = None
        self.job_description = None
        self.chat_history = []

    # ---------- Resume ----------

    def save_resume(self, resume):
        self.resume = resume

    def get_resume(self):
        return self.resume

    # ---------- Job Description ----------

    def save_job(self, job):
        self.job_description = job

    def get_job(self):
        return self.job_description

    # ---------- Chat History ----------

    def add_message(self, role, message):
        self.chat_history.append({
            "role": role,
            "message": message
        })

    def get_history(self):
        return self.chat_history

    def clear(self):
        self.resume = None
        self.job_description = None
        self.chat_history = []