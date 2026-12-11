def ler_numero(mensagem):
    """Pede um número até a pessoa digitar um valor válido. Aceita vírgula ou ponto."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Valor inválido! Digite um número, por exemplo 10 ou 2,5.")


while True:
    print("\n=== CALCULADORA ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "5":
        print("Programa encerrado!")
        break

    if opcao not in ("1", "2", "3", "4"):
        print("Opção inválida!")
        continue

    num1 = ler_numero("Digite o primeiro número: ")
    num2 = ler_numero("Digite o segundo número: ")

    if opcao == "1":
        resultado = num1 + num2
    elif opcao == "2":
        resultado = num1 - num2
    elif opcao == "3":
        resultado = num1 * num2
    elif opcao == "4":
        if num2 == 0:
            print("Não é possível dividir por zero.")
            continue
        resultado = num1 / num2
    else:
        print("Opção inválida!")
        continue

    print("\nResultado:", resultado)
