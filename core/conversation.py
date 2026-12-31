class ConversationManager:
    def __init__(self, max_messages=20):
        self.messages = []
        self.max_messages = max(1, max_messages)
    
    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })
        
        self.messages = self.messages[-self.max_messsages:]
    
    def add_user_message(self, content):
        self.add_message("user", content)
    
    def add_assistant_message(self, content):
        self.add_message("assistant", content)
    
    def get_messages(self):
        return self.messages.copy()

    def load_messages(self, messages):
        self.messages = messages[-self.max_messages:]
    
    def clear(self):
        self.messages.clear()