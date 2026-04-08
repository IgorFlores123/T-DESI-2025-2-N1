import unittest
import sqlite3

class Produto:
    def __init__(self, nome, quantidade_estoque):
        self.nome = nome
        self.quantidade_estoque = quantidade_estoque
        self.id = None


class ProdutoDAO:
    def __init__(self, conexao):
        self.conexao = conexao

    def salvar(self, produto):
        cursor = self.conexao.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome, quantidade_estoque) VALUES (?, ?)",
            (produto.nome, produto.quantidade_estoque)
        )
        self.conexao.commit()
        produto.id = cursor.lastrowid
        return produto

    def buscar_por_id(self, id_produto):
        cursor = self.conexao.cursor()
        cursor.execute(
            "SELECT id, nome, quantidade_estoque FROM produtos WHERE id = ?",
            (id_produto,)  # vírgula importante para ser tupla
        )
        linha = cursor.fetchone()
        if linha:
            produto = Produto(linha[1], linha[2])
            produto.id = linha[0]
            return produto
        return None


class TestProdutoDAO(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(':memory:')
        self.conexao.execute(
            "CREATE TABLE produtos (id INTEGER PRIMARY KEY, nome TEXT, quantidade_estoque TEXT)"
        )
        self.dao = ProdutoDAO(self.conexao)

    def test_salvar_e_buscar_objeto(self):
        produto_original = Produto("Arroz Doce", "50000")
        produto_salvo = self.dao.salvar(produto_original)

        produto_recuperado = self.dao.buscar_por_id(produto_salvo.id)

        self.assertIsNotNone(produto_recuperado)
        self.assertEqual(produto_original.nome, produto_recuperado.nome)
        self.assertEqual(produto_original.quantidade_estoque, produto_recuperado.quantidade_estoque)



    def tearDown(self):
        self.conexao.close()


if __name__ == '__main__':
    unittest.main()