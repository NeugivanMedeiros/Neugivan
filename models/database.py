

class Database:
    def _init_(sef, db_name = "tarefas.db"):
        self.db_name = db_name
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS tarefas (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            titulo TEXT NOT NULL,
                       concluído BOOLEAN NOT NULL
                       DEFAULT 0
                       )
                       """)
        conn.commit()
        conn.close()
        
    Database = Database()
    