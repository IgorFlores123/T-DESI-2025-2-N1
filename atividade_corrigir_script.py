import sqlite3

def criar_tabela_produto():
    conn = sqlite3.connect('banco_app.db')
    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tb_produto (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        nome TEXT NOT NULL, 
        preco REAL NOT NULL
    )
    """) 

    conn.close()
    cursor.close

criar_tabela_produto()