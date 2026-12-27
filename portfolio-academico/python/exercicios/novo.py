try:
    idade = int(input("Digite sua idade: "))
    if idade < 0:
        print("Digite uma idade existente!")
    elif idade >= 18:
        print("Você é maior de idade")
    else:
        print("Você é menor de idade")
except ValueError:
    print("Digite apenas números inteiros!")