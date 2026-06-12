from banco.conexao import conectar
from modelos.produto import Produto

def criar_tabela_produtos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS produtos (nome TEXT, preco REAL)")
    conexao.commit()
    conexao.close()

def listar_produtos():
    criar_tabela_produtos()  # Garante que a tabela existe
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT nome, preco FROM produtos")
    produtos = cursor.fetchall()
    conexao.close()
    return [Produto(nome, preco) for nome, preco in produtos]

def salvar_produto(nome, preco):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO produtos (nome, preco) VALUES (?, ?)", (nome, preco))
    conexao.commit()
    conexao.close()
