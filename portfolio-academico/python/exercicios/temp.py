celsius = float(input("Digite os graus: "))

def celsius_para_fahrenheit(celsius):
    calc = f = celsius * 1.8 + 32
    return calc

if celsius_para_fahrenheit(celsius) >= 35:
    print("Calor da bubônica")
elif celsius_para_fahrenheit(celsius) <= 5:
    print("Era do gelo")
else:
    print()

celsius_para_fahrenheit(celsius)