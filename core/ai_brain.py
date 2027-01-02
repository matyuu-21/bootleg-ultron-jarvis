class AIBrain:
    def __init__(self):
        self.provider = None
        self.model = None
        self.api_key = None

    def generated_response(self, messages):
        if not self.api_key:
            return "Conversation working, AI provider not connected"

        return "AI currently in development"