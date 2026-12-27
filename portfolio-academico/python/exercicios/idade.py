idade = int(input("Qual a sua idade? "))

def verificar_maioridade(idade):
    if idade >= 18:
        return True
    else:
        return False

if verificar_maioridade(idade):
    print("Você é maior de idade")
else:
    print("Você é menor de idade")