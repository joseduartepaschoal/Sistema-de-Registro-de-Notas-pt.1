import sqlite3

class SistemaNotasDB:
    def __init__(self, db_name='escola.db'):
        self.db_name = db_name

    def conectar(self):
        return sqlite3.connect(self.db_name)

    def criar_tabela(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                nota REAL NOT NULL
            )
        """)
        conn.commit()
        conn.close()

    def inserir_aluno(self, nome, nota):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO alunos (nome, nota) VALUES (?, ?)", (nome, nota))
        conn.commit()
        conn.close()

    def listar_alunos(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM alunos")
        dados = cursor.fetchall()
        conn.close()
        return dados

    def buscar_aluno(self, nome):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM alunos WHERE nome LIKE ?", ('%' + nome + '%',))
        dados = cursor.fetchall()
        conn.close()
        return dados

    def atualizar_aluno(self, id, nome, nota):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("UPDATE alunos SET nome=?, nota=? WHERE id=?", (nome, nota, id))
        conn.commit()
        conn.close()

    def deletar_aluno(self, id):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM alunos WHERE id=?", (id,))
        conn.commit()
        conn.close()