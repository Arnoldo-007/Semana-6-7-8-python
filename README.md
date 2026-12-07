# Sistema Bancário com Programação Orientada a Objetos

Projeto desenvolvido em Python para demonstrar os principais conceitos de Programação Orientada a Objetos (POO).

## Como executar

1. Tenha o Python 3 instalado.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
python main.py
```

Não é necessário instalar bibliotecas externas.

## Classes do projeto

- `Cliente`: representa o cliente e mantém uma lista de suas contas.
- `Conta`: classe abstrata com os atributos e operações comuns às contas.
- `ContaCorrente`: herda de `Conta` e possui limite.
- `ContaPoupanca`: herda de `Conta` e possui taxa de rendimento.

## Diagrama de classes

```mermaid
classDiagram
    class Cliente {
        -string nome
        -string email
        -list contas
        +adicionar_conta(conta)
        +listar_contas()
        +__str__()
        +__repr__()
    }

    class Conta {
        <<abstract>>
        -int numero
        -Cliente titular
        -float saldo
        +depositar(valor)
        +sacar(valor)
        +calcular_rendimento()*
        +__str__()
        +__repr__()
        +__eq__(outra)
        +__lt__(outra)
    }

    class ContaCorrente {
        -float limite
        +calcular_rendimento()
        +__str__()
    }

    class ContaPoupanca {
        -float taxa
        +calcular_rendimento()
        +__str__()
    }

    Cliente "1" o-- "0..*" Conta : possui
    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
```

## Conceitos aplicados

### Abstração
A classe `Conta` utiliza `ABC` e `@abstractmethod`. Por isso, ela define um modelo que deve ser seguido pelas classes filhas e não pode ser instanciada diretamente.

### Herança e super()
`ContaCorrente` e `ContaPoupanca` herdam de `Conta`. As duas utilizam `super().__init__()` para reaproveitar o construtor da classe mãe.

### Encapsulamento e @property
Os atributos são protegidos por propriedades e setters:

- O nome do cliente não pode ficar vazio.
- O e-mail precisa ter `@` e `.`.
- O número da conta deve ser positivo.
- O saldo não pode ser negativo.
- O limite não pode ser negativo.
- A taxa da poupança deve ficar entre 0 e 1.

As validações são executadas durante a criação e também quando os valores são alterados.

### Polimorfismo
As classes `ContaCorrente` e `ContaPoupanca` sobrescrevem `calcular_rendimento()`. Assim, o mesmo método produz resultados diferentes conforme o tipo de conta.

### Composição
Um cliente possui contas. Essa relação é representada pela lista de contas dentro de `Cliente`, em vez de usar herança, pois um cliente não é uma conta: ele possui contas.

### Métodos especiais
O projeto utiliza:

- `__str__`: apresentação amigável dos objetos.
- `__repr__`: representação técnica dos objetos.
- `__eq__`: compara contas pelo número.
- `__lt__`: permite ordenar contas pelo saldo.

## Testes e demonstração

O arquivo `main.py` cria cinco clientes e dez contas. Também demonstra:

- Depósitos e saques.
- Cálculo de rendimento usando polimorfismo.
- Comparação e ordenação de contas.
- Tratamento de erros com `try/except`.

## Estrutura dos arquivos

```text
sistema_bancario_poo/
├── classes.py
├── main.py
└── README.md
```
