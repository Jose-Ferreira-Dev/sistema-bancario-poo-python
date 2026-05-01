from MyRepr import Meta


class Conta(metaclass=Meta):
    """
    Classe base para contas bancárias.

    Define atributos e comportamentos comuns.
    """

    def __init__(self, num_serie, cliente, saldo_disp=0):
        self.num_serie = num_serie
        self.cliente = cliente
        self.saldo_disp = saldo_disp

    def mostrar_dados(self):
        """Exibe informações básicas da conta."""
        print(f"Número: {self.num_serie}")
        print(f"Saldo: {self.saldo_disp}")


class ContaCorrente(Conta):
    """
    Conta corrente com limite adicional (saldo extra).
    """

    def __init__(self, num_serie, cliente, saldo_disp=0, saldo_extra=0):
        super().__init__(num_serie, cliente, saldo_disp)
        self.saldo_extra = saldo_extra

    def mostrar_dados(self):
        """
        Sobrescreve o método da classe base,
        através do polimorfismo.
        """

        super().mostrar_dados()
        print(f"Limite: {self.saldo_extra}")


class ContaPoupanca(Conta):
    """
    Conta poupança (sem limite extra).
    """

    def __init__(self, num_serie, cliente, saldo_disp=0):
        super().__init__(num_serie, cliente, saldo_disp)
