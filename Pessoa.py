from MyRepr import Meta


class Pessoa(metaclass=Meta):
    """
    Classe base representando uma pessoa.

    Serve como abstração para outras entidades (ex: Cliente).
    """

    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade


class Cliente(Pessoa):
    """
    Representa um cliente do banco.

    Herda atributos de Pessoa e adiciona CPF e vínculo com conta.
    """

    def __new__(cls, *args, **kwargs):
        """Intercepta a criação da instância para log simples."""
        print("Cliente criado!")
        return super().__new__(cls)

    def __init__(self, nome, idade, cpf):
        # Mesma assinatura de Pessoa:
        super().__init__(nome, idade)
        self.cpf = cpf  # Novo atributo = Novo self
        self.conta = None

    def mostrar_dados(self):
        """
        Exibe os dados do cliente e, se existir,
        também os dados da conta associada.
        """
        print(f"\nCliente: {self.nome}")
        print(f"CPF: {self.cpf}")

        # Valida se conta existe
        if self.conta:
            self.conta.mostrar_dados()
        else:
            print("Sem Conta!")
