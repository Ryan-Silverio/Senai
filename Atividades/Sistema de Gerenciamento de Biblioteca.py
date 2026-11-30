
class Livro:
    # Construtor da classe Livro
    def __init__(self, titulo, autor, paginas, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponivel = disponivel

    def descricao(self):
        # Exibe as informações do livro
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Páginas: {self.paginas}")
        print(f"Disponível: {'Sim' if self.disponivel else 'Não'}")

    def emprestar(self):
        # Verifica se o livro está disponível
        if self.disponivel:
            self.disponivel = False
            print(f"O livro '{self.titulo}' foi emprestado.")
        else:
            raise Exception("Este livro não está disponível.")

    def devolver(self):
        # Altera o status de disponibilidade
        if not self.disponivel:
            self.disponivel = True
            print(f"O livro '{self.titulo}' foi devolvido.")
        else:
            raise Exception("Este livro já está disponível.")


# Classe Usuario
class Usuario:
    def __init__(self, nome, limite):
        self.nome = nome
        self.limite = limite
        self.livros_emprestados = []

    def emprestar_livro(self, livro):
        # Verifica o limite de empréstimos
        if len(self.livros_emprestados) >= self.limite:
            raise Exception("Você atingiu seu limite de empréstimos.")

        if not livro.disponivel:
            raise Exception("Livro indisponível para empréstimo.")

        livro.emprestar()
        self.livros_emprestados.append(livro)

    def devolver_livro(self, livro):
        # Verifica se o usuário possui o livro
        if livro not in self.livros_emprestados:
            raise Exception("Você não possui este livro emprestado.")

        livro.devolver()
        self.livros_emprestados.remove(livro)

    def listar_emprestimos(self):
        print(f"\nLivros emprestados por {self.nome}:")

        if not self.livros_emprestados:
            print("Nenhum livro emprestado.")
        else:
            for livro in self.livros_emprestados:
                print(f"- {livro.titulo}")


# Classe Aluno herdando de Usuario
class Aluno(Usuario):
    def __init__(self, nome):
        super().__init__(nome, 3)


# Classe Professor herdando de Usuario
class Professor(Usuario):
    def __init__(self, nome):
        super().__init__(nome, 5)


# Cadastro inicial de livros
biblioteca = [
    Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1178),
    Livro("Harry Potter", "J.K. Rowling", 320),
    Livro("Dom Casmurro", "Machado de Assis", 256),
    Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 96),
    Livro("1984", "George Orwell", 328)
]

# Cadastro de usuários
usuarios = []


# Menu principal
while True:
    print("\n" + "=" * 45)
    print("       SISTEMA DE GERENCIAMENTO")
    print("              DE BIBLIOTECA")
    print("=" * 45)

    print("1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Listar livros")
    print("4 - Cadastrar livro")
    print("5 - Emprestar livro")
    print("6 - Devolver livro")
    print("7 - Consultar empréstimos")
    print("0 - Sair")

    print("=" * 45)

    try:
        opcao = int(input("Escolha uma opção: "))

        # Cadastrar usuário
        if opcao == 1:
            nome = input("Digite o nome do usuário: ")

            if not nome.strip():
                raise ValueError("O nome não pode ficar vazio.")

            print("\n1 - Aluno")
            print("2 - Professor")

            tipo = int(input("Escolha o tipo de usuário: "))

            if tipo == 1:
                usuario = Aluno(nome)
            elif tipo == 2:
                usuario = Professor(nome)
            else:
                raise ValueError("Tipo de usuário inválido.")

            usuarios.append(usuario)
            print(f"\nUsuário {nome} cadastrado com sucesso!")

        # Listar usuários
        elif opcao == 2:
            print("\n--- USUÁRIOS CADASTRADOS ---")

            if not usuarios:
                print("Nenhum usuário cadastrado.")
            else:
                for i, usuario in enumerate(usuarios):
                    print(f"{i + 1} - {usuario.nome}")
                    print(f"Tipo: {type(usuario).__name__}")
                    print(f"Limite de empréstimos: {usuario.limite}")

        # Listar livros
        elif opcao == 3:
            print("\n--- LIVROS DA BIBLIOTECA ---")

            for i, livro in enumerate(biblioteca):
                print(f"\nLivro {i + 1}")
                livro.descricao()

        # Cadastrar livro
        elif opcao == 4:
            titulo = input("Título do livro: ")
            autor = input("Autor do livro: ")
            paginas = int(input("Quantidade de páginas: "))

            if not titulo.strip() or not autor.strip():
                raise ValueError("Título e autor são obrigatórios.")

            if paginas <= 0:
                raise ValueError("A quantidade de páginas deve ser positiva.")

            livro = Livro(titulo, autor, paginas)
            biblioteca.append(livro)

            print("\nLivro cadastrado com sucesso!")

        # Emprestar livro
        elif opcao == 5:
            if not usuarios or not biblioteca:
                raise Exception("Cadastre usuários e livros primeiro.")

            print("\n--- USUÁRIOS ---")

            for i, usuario in enumerate(usuarios):
                print(f"{i + 1} - {usuario.nome}")

            num_usuario = int(input("Escolha o usuário: "))

            if num_usuario < 1 or num_usuario > len(usuarios):
                raise ValueError("Usuário inválido.")

            usuario = usuarios[num_usuario - 1]

            print("\n--- LIVROS ---")

            for i, livro in enumerate(biblioteca):
                status = "Disponível" if livro.disponivel else "Indisponível"
                print(f"{i + 1} - {livro.titulo} ({status})")

            num_livro = int(input("Escolha o livro: "))

            if num_livro < 1 or num_livro > len(biblioteca):
                raise ValueError("Livro inválido.")

            livro = biblioteca[num_livro - 1]

            usuario.emprestar_livro(livro)

        # Devolver livro
        elif opcao == 6:
            if not usuarios:
                raise Exception("Nenhum usuário cadastrado.")

            for i, usuario in enumerate(usuarios):
                print(f"{i + 1} - {usuario.nome}")

            num_usuario = int(input("Escolha o usuário: "))

            if num_usuario < 1 or num_usuario > len(usuarios):
                raise ValueError("Usuário inválido.")

            usuario = usuarios[num_usuario - 1]

            usuario.listar_emprestimos()

            if not usuario.livros_emprestados:
                continue

            num_livro = int(input("Digite o número do livro na lista geral: "))

            if num_livro < 1 or num_livro > len(biblioteca):
                raise ValueError("Número de livro inválido.")

            livro = biblioteca[num_livro - 1]

            usuario.devolver_livro(livro)

        # Consultar empréstimos
        elif opcao == 7:
            if not usuarios:
                print("Nenhum usuário cadastrado.")
            else:
                for usuario in usuarios:
                    usuario.listar_emprestimos()

        # Encerrar sistema
        elif opcao == 0:
            print("\nSistema encerrado. Até logo!")
            break

        else:
            print("\nOpção inválida! Tente novamente.")

    except ValueError as erro:
        print(f"\nErro de entrada: {erro}")

    except Exception as erro:
        print(f"\nErro: {erro}")
