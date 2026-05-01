"""
Arquivo principal de execução.

Demonstra o uso das classes Banco e Cliente, evidenciando conceitos de:
- Abstração (Banco gerencia regras)
- Herança (Cliente herda de Pessoa)
- Polimorfismo (mostrar_dados em diferentes classes)
"""

from Pessoa import Cliente
from Banco import Banco

# Cria a instancia de Banco:
banco1 = Banco("Nexus")

# Cria a instancia de Cliente:
cliente1 = Cliente("José", 23, "xxx.xxx.x65-70")

# Adiciona Cliente a Banco:
banco1.adicionar_cliente(cliente1)

# Vincula conta ao cliente:
banco1.criar_conta_corrente(cliente1, 500, 2500)

# Faz check-up discreto e retorna possiveis erros de forma simples:
banco1.validar()

# Apresenta os dados:
banco1.mostrar_dados()
