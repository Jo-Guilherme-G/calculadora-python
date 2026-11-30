def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: Impossível dividir por zero!"
    return a / b

def calculadora():
    print("=== Calculadora Python ===")
    print("Digite 'sair' para encerrar.\n")

    while True:
        entrada1 = input("Digite o primeiro número (Ou 'sair'): ")

        if entrada1.lower() == 'sair':
            print("Até logo!")
            break

        try:
            num1 = float(entrada1)
        except ValueError:
            print("Por favor, digite um valor válido.\n")
            continue

        operacao = input("Escolha a operação (+, -, *, /): ")

        if operacao not in ['+', '-', '*', '/']:
            print("Operação inválida. Tente novamente.\n")
            continue

        try:
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Por favor, digite um número válido.\n")
            continue

        if operacao == "+":
            resultado = somar(num1, num2)
        elif operacao == "-":
            resultado = subtrair(num1, num2)
        elif operacao == "*":
            resultado = multiplicar(num1, num2)
        elif operacao == "/":
            resultado = dividir(num1, num2)

        print(f"-> Resultado: {num1} {operacao} {num2} = {resultado}\n")

calculadora()
