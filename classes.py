from abc import ABC, abstractmethod


class Cliente:
    """Representa uma pessoa que possui contas no banco."""

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        self._contas = []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome não pode ficar vazio.")
        self._nome = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not isinstance(valor, str) or "@" not in valor or "." not in valor:
            raise ValueError("E-mail inválido.")
        self._email = valor

    def adicionar_conta(self, conta):
        """Adiciona uma conta à lista do cliente."""
        if not isinstance(conta, Conta):
            raise TypeError("É necessário informar um objeto Conta.")
        self._contas.append(conta)

    def listar_contas(self):
        return self._contas.copy()

    def __str__(self):
        return f"Cliente: {self.nome} | E-mail: {self.email}"

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, email={self.email!r})"


class Conta(ABC):
    """Classe abstrata que define o comportamento básico de uma conta."""

    def __init__(self, numero, titular, saldo=0):
        if not isinstance(numero, int) or numero <= 0:
            raise ValueError("O número da conta deve ser um inteiro positivo.")
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("Número da conta inválido.")
        self._numero = valor

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, valor):
        if not isinstance(valor, Cliente):
            raise TypeError("O titular deve ser um objeto Cliente.")
        self._titular = valor

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if not isinstance(valor, (int, float)) or valor < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = float(valor)

    def depositar(self, valor):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O depósito deve ser maior que zero.")
        self.saldo += valor

    def sacar(self, valor):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError("O saque deve ser maior que zero.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= valor

    @abstractmethod
    def calcular_rendimento(self):
        """Calcula o rendimento específico de cada tipo de conta."""
        pass

    def __str__(self):
        return (f"Conta {self.numero} | Titular: {self.titular.nome} "
                f"| Saldo: R$ {self.saldo:.2f}")

    def __repr__(self):
        return (f"{self.__class__.__name__}(numero={self.numero}, "
                f"titular={self.titular.nome!r}, saldo={self.saldo:.2f})")

    def __eq__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.numero == outra.numero

    def __lt__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.saldo < outra.saldo


class ContaCorrente(Conta):
    """Conta que possui rendimento simbólico de 0,1% ao período."""

    def __init__(self, numero, titular, saldo=0, limite=500):
        super().__init__(numero, titular, saldo)
        self.limite = limite

    @property
    def limite(self):
        return self._limite

    @limite.setter
    def limite(self, valor):
        if not isinstance(valor, (int, float)) or valor < 0:
            raise ValueError("O limite não pode ser negativo.")
        self._limite = float(valor)

    def calcular_rendimento(self):
        return self.saldo * 0.001

    def __str__(self):
        return (f"Conta Corrente {self.numero} | Titular: {self.titular.nome} "
                f"| Saldo: R$ {self.saldo:.2f} | Limite: R$ {self.limite:.2f}")


class ContaPoupanca(Conta):
    """Conta que rende 0,5% sobre o saldo por período."""

    def __init__(self, numero, titular, saldo=0, taxa=0.005):
        super().__init__(numero, titular, saldo)
        self.taxa = taxa

    @property
    def taxa(self):
        return self._taxa

    @taxa.setter
    def taxa(self, valor):
        if not isinstance(valor, (int, float)) or not 0 <= valor <= 1:
            raise ValueError("A taxa deve estar entre 0 e 1.")
        self._taxa = float(valor)

    def calcular_rendimento(self):
        return self.saldo * self.taxa

    def __str__(self):
        return (f"Conta Poupança {self.numero} | Titular: {self.titular.nome} "
                f"| Saldo: R$ {self.saldo:.2f} | Taxa: {self.taxa * 100:.2f}%")
