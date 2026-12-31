from core.ai_brain import AIBrain
from core.conversation import ConversationManager
from core.memory import Memory

class Assistant:
    def __init__(self, database_path=None):
        self.ai_brain = AIBrain()
        self.conversation = ConversationManager()
        self.memory = Memory(database_path)
        
        saved_messages = self.memory.load_messages(
            self.conversation.max_messages
        )
        
        self.conversation.load_messages(saved_messages)
    
    def process_message(self, message):
        message = message.strip()
        
        if not message:
            return ""

        self.conversation.add_user_message(message)
        self.memory.save_message("user", message)
        
        response = self.ai_brain.generate_response(
            self.conversation.get_messages()
        )
        
        self.conversation.add_assistant_message(response)
        self.memory.save_message("assistant", response)
        
        return response

    def clear_conversation(self):
        self.conversation.clear()
        self.memory.clear_memory()