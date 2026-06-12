from servicos.estoque import consultar_estoque

class TelaProdutos:
    def carregar(self):
        return consultar_estoque()
