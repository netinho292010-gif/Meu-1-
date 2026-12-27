celsius = float(input("Digite a temperatura da sua localidade: "))
escolha = input("Para qual medida de temperatura deseja converter? (Farenheit ou Kelvin): ").strip()

def celsius_para_kelvin(celsius):
    kelvin = celsius + 273.15
    return kelvin

def celsius_para_fahrenheit(celsius):
    fahrenheit = celsius * 1.8 + 32
    return fahrenheit

if escolha == "Kelvin" or escolha == "k":
    print(f"A temperatura em Kelvin é: {celsius_para_kelvin(celsius):.2f}")

elif escolha == "Farenheit" or escolha == "f":
    print(f"A temperatura em Fahrenheit é: {celsius_para_fahrenheit(celsius):.2f}")
    
else:
    print("Escolha inválida. Por favor, digite 'Farenheit' ou 'Kelvin'.")