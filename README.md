# 🏦 Sistema Bancário em Python (POO)

![Python](https://img.shields.io/badge/Python-3.x-blue)

Projeto desenvolvido com foco em aplicar conceitos de **Programação Orientada a Objetos (POO)** na prática, simulando um sistema bancário simples com gerenciamento de clientes e contas.

---

## 📚 Conceitos aplicados

Este projeto demonstra na prática:

* ✅ **Abstração**
  A classe `Banco` centraliza as regras de negócio

* ✅ **Herança**
  `Cliente` herda atributos e comportamentos de `Pessoa`

* ✅ **Polimorfismo**
  Sobrescrita do método `mostrar_dados()` nas contas

* ✅ **Encapsulamento**
  Uso de atributos internos como `_sequencia_conta`

* ✅ **Metaclasses**
  Customização automática do método `__repr__` para debug

---

## 🧠 Estrutura do Projeto

```bash
.
├── main.py
├── Banco.py
├── Pessoa.py
├── Contas.py
├── MyRepr.py
```

### 📌 Descrição dos módulos

* **Banco.py**
  Responsável por gerenciar clientes, contas e regras do sistema

* **Pessoa.py**
  Define a classe base `Pessoa` e a classe `Cliente`

* **Contas.py**
  Implementa os tipos de conta (`ContaCorrente` e `ContaPoupanca`)

* **MyRepr.py**
  Metaclass que injeta automaticamente um `__repr__` customizado

* **main.py**
  Arquivo principal de execução do sistema

---

## 🚀 Como executar

```bash
# Clone o repositório
git clone https://github.com/Jose-Ferreira-Dev/sistema-bancario-poo-python.git

# Acesse a pasta
cd sistema-bancario-poo-python

# Execute o projeto
python3 main.py

#Ou
python -m main
```

---

## 💻 Exemplo de saída

```bash
Cliente criado!
✅ Conta corrente criada com sucesso

🔍 Validação do Banco:
✔ Validação finalizada

🏦 Banco: Nexus

Clientes:

Cliente: José
CPF: xxx.xxx.x65-70
Número: 1001
Saldo: 500
Limite: 2500
```

---

## ⚙️ Funcionalidades

* ✔ Cadastro de clientes
* ✔ Criação de conta corrente
* ✔ Criação de conta poupança
* ✔ Validação de integridade dos dados
* ✔ Exibição estruturada das informações
* ✔ Representação automática de objetos (`__repr__`)

---

## 🔧 Possíveis melhorias

* 🔹 Implementar persistência de dados (SQLite ou JSON)
* 🔹 Adicionar testes automatizados com pytest
* 🔹 Criar uma API com FastAPI
* 🔹 Implementar validação real de CPF
* 🔹 Separar camadas (domain, service, repository)

---

## 📌 Observações

Este projeto foi desenvolvido com fins educacionais para consolidar conceitos fundamentais de POO em Python.

---

## 👨‍💻 Autor

Feito por **José Marcelo Ferreira da Silva**

🔗 https://github.com/Jose-Ferreira-Dev/
