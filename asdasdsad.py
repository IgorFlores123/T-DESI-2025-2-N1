
import sqlite3
#1. Estabelecendo a conexão
conexao = sqlite3.connect("escola.db")
cursor = conexao.cursor()

#2. Dados hipotéticos
nome_aluno = "roberto"
matricula = 123456

#3. Garante que a tabela exista
cursor.execute("""
CREATE TABLE IF NOT EXISTS alunos (
id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
matricula INTEGER NOT NULL
)
""")

#4. Execução da query com passagem segura
comando_sql = "INSERT INTO alunos (nome, matricula) VALUES (?, ?)"
valores = (nome_aluno, matricula)
cursor.execute(comando_sql, valores)



#5. Confirmação e Encerramento
conexao.commit()
cursor.close()
conexao.close()
print("Aluno cadastrado com sucesso!")

