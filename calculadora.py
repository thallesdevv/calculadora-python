import math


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


def potencia(a, b):
    if a == 0 and b < 0:
        raise ZeroDivisionError("Zero não pode ser elevado a um expoente negativo.")
    try:
        resultado = a ** b
    except OverflowError:
        raise OverflowError("Resultado grande demais para calcular.") from None
    if isinstance(resultado, complex):  # ex.: (-8) ** 0,5
        raise ValueError("Essa potência não tem resultado entre os números reais.")
    return resultado


def resto(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a % b


OPERACOES = {
    "1": ("Soma", soma),
    "2": ("Subtração", subtracao),
    "3": ("Multiplicação", multiplicacao),
    "4": ("Divisão", divisao),
    "5": ("Potência", potencia),
    "6": ("Resto da divisão", resto),
}
OPCAO_SAIR = "7"


def ler_numero(mensagem):
    """Pede um número até a pessoa digitar um valor válido. Aceita vírgula ou ponto."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(texto)
        except ValueError:
            pass
        else:
            if math.isfinite(numero):  # recusa "nan" e "inf", que o float() aceita
                return numero
        print("Valor inválido! Digite um número, por exemplo 10 ou 2,5.")


def formatar_numero(valor):
    """Mostra 15 em vez de 15.0 e 0,3 em vez de 0.30000000000000004, com vírgula decimal."""
    if valor == 0:
        valor = 0.0  # evita mostrar "-0"
    return f"{valor:.15g}".replace(".", ",")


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
            if not math.isfinite(resultado):  # ex.: 1e308 * 10
                raise OverflowError("Resultado grande demais para calcular.")
        except (ZeroDivisionError, OverflowError, ValueError) as erro:
            print(erro)
            continue

        print("\nResultado:", formatar_numero(resultado))


if __name__ == "__main__":
    main()
