import time

def calc(peso, alt):
    a = alt * alt 
    imc = peso / a
    print(f"Seu IMC é: {imc:02d}")
    if imc < 18.5:
        print("Você está abaixo do peso!")
    elif imc == 18.5 or 24.9:
        print("Peso ideal(adequado)")
    elif imc == 25.0 or 29.9:
        print("Você está sobrepeso(acima do peso)")
    elif imc == 30.0 or 34.9:
        print("Obesidade grau I")
    elif imc == 35.0 or 39.9:
        print("Obesidade grau II")
    elif imc >= 40.0:
        print("Obesidade grau III")
    return imc

peso = float(input("Qual seu peso atual: "))
alt = float(input("Digite sua altura atual: "))
calc(peso, alt)