from classes import Cliente, ContaCorrente, ContaPoupanca


def demonstrar_sistema():
    print("=== SISTEMA BANCÁRIO ===\n")

    # Criação de clientes
    clientes = [
        Cliente("Ana Silva", "ana@email.com"),
        Cliente("Bruno Lima", "bruno@email.com"),
        Cliente("Carla Souza", "carla@email.com"),
        Cliente("Diego Alves", "diego@email.com"),
        Cliente("Eduarda Costa", "eduarda@email.com"),
    ]

    # Criação de 10 contas (5 correntes e 5 poupanças)
    contas = [
        ContaCorrente(1, clientes[0], 1000, 300),
        ContaPoupanca(2, clientes[0], 1500),
        ContaCorrente(3, clientes[1], 800, 200),
        ContaPoupanca(4, clientes[1], 2000),
        ContaCorrente(5, clientes[2], 500, 100),
        ContaPoupanca(6, clientes[2], 1200),
        ContaCorrente(7, clientes[3], 2500, 500),
        ContaPoupanca(8, clientes[3], 3000),
        ContaCorrente(9, clientes[4], 900, 250),
        ContaPoupanca(10, clientes[4], 1800),
    ]

    # Composição: cada cliente mantém suas contas
    for cliente, conta_corrente, conta_poupanca in zip(
        clientes, contas[::2], contas[1::2]
    ):
        cliente.adicionar_conta(conta_corrente)
        cliente.adicionar_conta(conta_poupanca)

    print("--- Clientes ---")
    for cliente in clientes:
        print(cliente)

    print("\n--- Contas e polimorfismo ---")
    for conta in contas:
        rendimento = conta.calcular_rendimento()
        print(conta)
        print(f"Rendimento calculado: R$ {rendimento:.2f}\n")

    print("--- Operações bancárias ---")
    contas[0].depositar(200)
    contas[0].sacar(100)
    print(f"Saldo da conta 1 após depósito e saque: R$ {contas[0].saldo:.2f}")

    print("\n--- Comparação e ordenação ---")
    print(f"Conta 1 é igual à conta 2? {contas[0] == contas[1]}")
    contas_ordenadas = sorted(contas)
    print("Contas ordenadas pelo saldo:")
    for conta in contas_ordenadas:
        print(f"Conta {conta.numero}: R$ {conta.saldo:.2f}")

    print("\n--- Tratamento de erros ---")
    try:
        contas[0].sacar(999999)
    except ValueError as erro:
        print(f"Erro ao sacar: {erro}")

    try:
        Cliente("Pessoa Teste", "email_invalido")
    except ValueError as erro:
        print(f"Erro ao cadastrar cliente: {erro}")

    try:
        contas[0].saldo = -100
    except ValueError as erro:
        print(f"Erro ao alterar saldo: {erro}")

    print("\nDemonstração finalizada.")


if __name__ == "__main__":
    demonstrar_sistema()
