from interface.tela_produtos import TelaProdutos
from interface.tela_vendas import TelaVendas
from banco.produtos_db import salvar_produto
from modelos.produto import Produto
from modelos.cliente import Cliente

def iniciar():
    print("Sistema iniciado")
    tela_produtos = TelaProdutos()
    tela_vendas = TelaVendas()
    
    while True:
        print("\nMenu:")
        print("1. Listar Produtos")
        print("2. Vender Produto")
        print("3. Adicionar Produto")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            produtos = tela_produtos.carregar()
            if produtos:
                print("Produtos disponíveis:")
                for produto in produtos:
                    print(f"- {produto.nome}: R$ {produto.preco:.2f}")
            else:
                print("Nenhum produto disponível.")
                
        elif opcao == "2":
            nome_produto = input("Nome do produto: ")
            nome_cliente = input("Nome do cliente: ")
            produto = Produto(nome_produto, 10.0)  # Preço fixo para o exemplo
            cliente = Cliente(nome_cliente)
            tela_vendas.vender(produto, cliente)
            print(f"Venda registrada para {cliente.nome} - Produto: {produto.nome}")
        
        elif opcao == "3":
            nome_novo_produto = input("Nome do novo produto: ")
            preco_novo_produto = float(input("Preço do novo produto: "))
            salvar_produto(nome_novo_produto, preco_novo_produto)
            print(f"Produto '{nome_novo_produto}' adicionado com sucesso!")
        
        elif opcao == "4":
            print("Saindo do sistema...")
            break
            
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    iniciar()
