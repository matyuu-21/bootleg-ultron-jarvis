class AIBrain:
    def __init__(self):
        self.provider = None
        self.model = None
        self.api_key = None
    
    def generate_response(self, messages):
        if not self.api_key:
            return (
                "Conversatiom working, AI provider is not yet connected"
                "Currently in Development"
            )
        
        return "Ai is not yet intergrated"