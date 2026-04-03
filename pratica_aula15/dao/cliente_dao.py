from models.cliente import Cliente
import sqlite3

class ClienteDAO:
    def __init__(self, db_path: str = 'meu_banco.db'):
        self.db_path = db_path
        
    def salvar(self, cliente: Cliente):
        conexao = sqlite3.connect(self.db_path)
        cursor = conexao.cursor()
        sql = "INSERT INTO cliente (id, nome, email) VALUES (?, ?, ?)"
        valores = (cliente.id, cliente.nome, cliente.email)
        try:
            sql = "INSERT INTO cliente (id, nome, email) VALUES (?, ?, ?)"
            valores = (cliente.id, cliente.nome, cliente.email)
            cursor.execute(sql, valores)
            conexao.commit()
            print("informações salvas!")
        except sqlite3.Error as erro:
            print(f"ERRO DAO: Falha ao salvar informações. Detalhes: {erro}")
        finally:
            conexao.close()
            cursor.close()
        
    def criar_tabela(self):
        conexao = sqlite3.connect(self.db_path)
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cliente (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL
        )
        """)
            
        conexao.commit()
        conexao.close()
    def listar_todos(self):
        conexao = sqlite3.connect(self.db_path) 
        cursor = conexao.cursor()
        cursor.execute("SELECT id, nome, email FROM cliente")
        resultado_bruto = cursor.fetchall()

        lista_dados = []
        for linha in resultado_bruto:
                cliente_dicionario = {
                    "id": linha[0],
                    "nome": linha[1],
                    "email": linha[2]
                }
                lista_dados.append(cliente_dicionario)

        conexao.close()

        print("---RELATÓRIO DO SISTEMA---")
        for cliente in lista_dados:
            print(f"[{cliente['id']}] Nome: {cliente['nome']} Email: {cliente['email']}")