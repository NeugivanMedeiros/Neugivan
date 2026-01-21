from database import *

class Tarefa:
    def __init__(self, titulo, concluido - False, id = None):
        self.titulo = titulo
        self.concluido = concluido
        sel.id = id
        self.db = Database()

        def save(self):
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO tarefas (titulo, concluido) VALUES (?, ?)", (self.titulo, self.concluido))        pass
            conn.commit()
            self.id = cursor.lastrowid
            conn.close()

            def to_dict(self):
                return{
                    'id': self.id,
                    'titulo': self.titulo,
                    'concluido': self.concluido
                }
            
            @classmethod
            def find_all(cls):
                 conn = self.db.get_connection()
                 cursor = conn.cursor()
                 cursor.execute('SELECT * FROM tarefas')
                 registros = cursor.fatchall()
                 conn.close()

                 object_list = []

                 for linha in registros:
                     id_banco, titulo_banco, status_banco = linha
                     nova_tarefa = cls(titulo_banco, status_banco, id_banco)
                     object_list.append(nova_tarefa)

                return object_list
        
        