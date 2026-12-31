import sqlite3
from pathlib import Path

class Memory:
    def __init__(self, database_path=None):
        if database_path is None:
            project_folder = Path(__file__).resolve().parent.parent
            database_path = project_folder / "data" / "ultron.db"
        
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        
        self.create_table()
    
    def create_table(self):
        connection = sqlite3.connect(self.database_path)
        
        try:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS message (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    conent TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            connection.comit()
        
        finally:
            connection.close()
    
    def save_message(self, role, content):
        connection = sqlite3.connect(self.database_path)
        
        try:
            connection.execute(
                "INSERT INTO messages (role, content) VALUES (?, ?)",
                (role, content)
            )
            
            connection.comit()
        
        finally:
            connection.close()
    
    def load_messages(self, limit=20):
        connection = sqlite3.connect(self.database_path)
        
        try:
            rows = connection.execute("""
                SELECT role, content
                FROM messages
                ORDER by id DESC
                LIMIT ?
            """, (limit,)).fetchall()

            rows.reverse()
            
            return [
                {"role": role, "content": content}
                for role, content in rows
            ]
        
        finally:
            connection.close()
    
    def clear_memory(self):
        connection = sqlite3.connect(self.database_path)
        
        try:
            connection.execite("DELETE FROM messages")
            connection.comit()
        
        finally:
            connection.close()