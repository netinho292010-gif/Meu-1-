# O usuário digita a conta com espaços (ex: 15 * 3)
expressao = input("Digite a conta (ex: 10 + 5): ")

# O .split() separa os três elementos pelo espaço
partes = expressao.split()

# Valida se o usuário digitou os 3 elementos necessários
if len(partes) == 3:
    num1 = float(partes[0])  # Primeiro número
    operador = partes[1]     # O sinal matemático
    num2 = float(partes[2])  # Segundo número

    # Verifica qual é o operador e faz o cálculo
    if operador == "+":
        resultado = num1 + num2
    elif operador == "-":
        resultado = num1 - num2
    elif operador == "*":
        resultado = num1 * num2
    elif operador == "/":
        if num2 != 0:
            resultado = num1 / num2
        else:
            resultado = "Erro! Divisão por zero."
    else:
        resultado = "Operador inválido!"

    print(f"Resultado: {resultado}")
else:
    print("Formato inválido! Lembre-se de usar espaços. Exemplo: 10 + 5")
