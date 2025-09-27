# === Funções matemáticas ===
def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        raise ValueError("Erro: divisão por zero não é permitida.")
    return a / b


# === Programa principal ===
while True:
    print("\n=== CALCULADORA SIMPLES ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "0":
        print("Saindo do programa... Até logo!")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida. Tente novamente.")
        continue

    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))

        if opcao == "1":
            print(f"Resultado: {soma(n1, n2)}")
        elif opcao == "2":
            print(f"Resultado: {subtracao(n1, n2)}")
        elif opcao == "3":
            print(f"Resultado: {multiplicacao(n1, n2)}")
        elif opcao == "4":
            try:
                print(f"Resultado: {divisao(n1, n2)}")
            except ValueError as e:
                print(e)

    except ValueError:
        print("Entrada inválida. Digite apenas números.")
