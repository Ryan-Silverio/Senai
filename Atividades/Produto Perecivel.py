from datetime import date

class ProdutoPerecivel:
    def __init__(self, nome, preco, estoque, data_validade):
            super(). __init__(nome, preco, estoque)
            self._validade = data_validade

    def get_data_validade(self):
          return self._validade

    def get_data_validade(self, data):
        if isinstance(data, date):
            self._validade = data
        else:
               print("data_validade deve ser um objeto date(aaaa, mm, dd)")

    def esta_vencido(self):
        return date.today() > self._validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self._validade}")
        if self.esta_vencido():
              print("PRODUTO VENCIDO!")
        else:
            print("Produto dentro do prazo.")