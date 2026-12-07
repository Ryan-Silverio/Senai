class Nome:
    def __init__(self, nome):
        self.__nome = ""
        self.set_nome(nome)
    
    # Getter
    def get_nome(self):
        return self.__nome

    # Setter
    def set_nome(self, novo_nome):
        if 2 <= len(novo_nome) <= 100:
            self.__nome = novo_nome
        else:
            print("Nome inválido. Deve ter entre 2 e 100 caracteres. Operação ignorada.")

# Testes
pessoa = Nome("João")

print("Nome:", pessoa.get_nome())

# Alterar nome
pessoa.set_nome("Maria")
print("Novo nome:", pessoa.get_nome())

# Tentar alterar para um nome inválido
pessoa.set_nome("A")

print("Nome atual:", pessoa.get_nome())