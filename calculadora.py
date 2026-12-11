def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b


def multiplicacao(a, b):
    return a * b


def divisao(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b


OPERACOES = {
    "1": ("Soma", soma),
    "2": ("Subtração", subtracao),
    "3": ("Multiplicação", multiplicacao),
    "4": ("Divisão", divisao),
}
OPCAO_SAIR = "5"


def ler_numero(mensagem):
    """Pede um número até a pessoa digitar um valor válido. Aceita vírgula ou ponto."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Valor inválido! Digite um número, por exemplo 10 ou 2,5.")


def mostrar_menu():
    print("\n=== CALCULADORA ===")
    for codigo, (nome, _) in OPERACOES.items():
        print(f"{codigo} - {nome}")
    print(f"{OPCAO_SAIR} - Sair")


def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == OPCAO_SAIR:
            print("Programa encerrado!")
            break

        if opcao not in OPERACOES:
            print("Opção inválida!")
            continue

        num1 = ler_numero("Digite o primeiro número: ")
        num2 = ler_numero("Digite o segundo número: ")

        _, operacao = OPERACOES[opcao]
        try:
            resultado = operacao(num1, num2)
        except ZeroDivisionError as erro:
            print(erro)
            continue

        print("\nResultado:", resultado)


if __name__ == "__main__":
    main()
