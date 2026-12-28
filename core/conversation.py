class ConversationManager:
    def __init__(self, max_messages=20):
        self.messages = []
        self.max_messages = max_messages
    
    def add_message(self, role, content):
        self.messages.append({
            "role": role,
            "content": content
        })
        
        self.messages = self.messages[-self.max_messages:]
    
    def add_user_message(self, content):
        self.add_message("user", content)
    
    def add_assistant_message(self, contemt):
        self.add_message("assistant". content)
    
    def get_message(self):
        return self.message.copy()
    
    def clear(self):
        self.messages.clear()