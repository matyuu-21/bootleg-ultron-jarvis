from core.ai_brain import AIBrain
from core.conversation import ConversationManager

class Assistant:
    def __init__(self):
        self.ai_brain = AIBrain()
        self.conversation = ConversationManager()
        
    def process_message(self, message):
        message = message.strip()
        
        if not message:
            return ""

        self.conversation.add_user_message(message)
        
        response = self.ai_brain.generate_response(
            self.conversation.get_messages()
        )
        
        self.converstaion.add_assistant_message(response)
        
        return response

    def clear_conversation(self):
        self.conversation.clear()