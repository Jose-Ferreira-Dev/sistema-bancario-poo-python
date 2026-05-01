from MyRepr import Meta
from Contas import ContaCorrente, ContaPoupanca
from Pessoa import Cliente


class Banco(metaclass=Meta):
    """
    Classe responsável por gerenciar clientes e contas.

    Centraliza regras de negócio (abstração do sistema bancário).
    """

    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.contas = []
        self._sequencia_conta = 1000

    # --------- GERADOR ---------
    def _gerar_numero(self):
        """Gera um número sequencial único para contas."""
        self._sequencia_conta += 1
        return self._sequencia_conta

    # --------- CADASTRO ---------
    def adicionar_cliente(self, cliente):
        """
        Adiciona um cliente ao banco, validando duplicidade de CPF.
        """
        for c in self.clientes:
            if c.cpf == cliente.cpf:
                print("❌ CPF já cadastrado")
                return
        self.clientes.append(cliente)

    # --------- CRIAÇÃO DE CONTAS ---------

    def criar_conta_corrente(self, cliente, saldo_inicial=0, limite=0):
        """
        Cria uma conta corrente para um cliente.
        """
        if cliente not in self.clientes:
            print("❌Cliente não pertence ao banco")
            return

        if cliente.conta is not None:
            print("❌ Cliente já possui conta")
            return

        numero = self._gerar_numero()

        conta = ContaCorrente(numero, cliente, saldo_inicial, limite)

        cliente.conta = conta
        self.contas.append(conta)

        print("✅ Conta corrente criada com sucesso")
        return conta

    # --------- CRIAÇÃO DE CONTAS ---------

    def criar_conta_poupanca(self, cliente, saldo_inicial=0):
        """
        Cria uma conta poupança para um cliente.
        """
        if cliente not in self.clientes:
            print("❌Cliente não pertence ao banco")
            return
        if cliente.conta is not None:
            print("❌ Cliente já possui conta")
            return

        numero = self._gerar_numero()

        conta = ContaPoupanca(numero, cliente, saldo_inicial)

        cliente.conta = conta
        self.contas.append(conta)

        print("✅ Conta poupança criada com sucesso")
        return conta

    # --------- VALIDAÇÃO ---------

    def validar(self):
        """
        Verifica inconsistências entre clientes e contas.
        """
        print("\n🔍 Validação do Banco:")

        for conta in self.contas:
            if conta.cliente is None:
                print(f"❌ Conta {conta.num_serie} sem cliente")

        for cliente in self.clientes:
            if cliente.conta is None:
                print(f"❌ Cliente {cliente.nome} sem conta")

            elif cliente.conta.cliente != cliente:
                print(f"❌ Inconsistência na conta {cliente.conta.num_serie}")
            print("✔ Validação finalizada")

    # --------- EXIBIÇÃO ---------

    def mostrar_dados(self):
        """
        Exibe todos os clientes e suas respectivas contas.
        """
        print(f"\n🏦 Banco: {self.nome}")

        print("\nClientes:")
        for cliente in self.clientes:
            cliente.mostrar_dados()
