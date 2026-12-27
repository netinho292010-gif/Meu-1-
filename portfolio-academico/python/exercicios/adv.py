import random

n = random.randint(1, 100)
pc = random.choice([n])

user = None
tentativas = 5

while user != pc and tentativas > 0:
    user = int(input("\nEscolha um número de 1 a 100: "))
    tentativas -= 1

    if user == pc:
        print("O número que você escolheu é MAIOR que o número aleatório. Tente novamente!")
        user = int(input("\nEscolha um número de 1 a 100: "))

    elif user < pc:
        print("O número que você escolheu é MENOR que o número aleatório. Tente novamente!")
        user = int(input("\nEscolha um número de 1 a 100: "))

    else:
        print(f"Parabéns! Você acertou o número aleatório")