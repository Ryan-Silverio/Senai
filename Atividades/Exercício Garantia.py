
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def exibir(self):
        print(f"Nome: {self.nome}")
        print(f"Preço: R$ {self.preco:.2f}")


class ProdutoGarantia(Produto):
    def __init__(self, nome, preco, meses):
        super().__init__(nome, preco)
        self.__garantia_meses = 2
        self.set_garantia_meses(meses)

    # Getter
    def get_garantia_meses(self):
        return self.__garantia_meses

    # Setter
    def set_garantia_meses(self, meses):
        if not isinstance(meses, int) or meses < 2:
            raise ValueError("A garantia deve ser de no mínimo 2 meses.")

        self.__garantia_meses = meses

    # Método exibir
    def exibir(self):
        super().exibir()
        print(f"Garantia {self.__garantia_meses} meses")


# Testes
produto = ProdutoGarantia("Notebook", 3500.00, 12)

produto.exibir()

print("Meses de garantia:", produto.get_garantia_meses())

produto.set_garantia_meses(24)

print("\nApós alterar a garantia:")
produto.exibir()
