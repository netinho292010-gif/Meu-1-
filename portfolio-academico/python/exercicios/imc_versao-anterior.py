peso = float(input("Digite seu peso atual:  "))
alt= float(input("Digite sua altura:  "))

def calc_imc(peso, alt):
    a = peso / alt
    imc = a ** alt
    return imc
print(f"Seu IMC é: {calc_imc(peso, alt):.2f}")