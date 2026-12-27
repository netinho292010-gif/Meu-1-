import random

opcao_usuario =input("Escolha uma opção (pedra, papel ou tesoura):").lower()

opcao_jogo = (["pedra", "papel", "tesoura"])

opcao_pc = random.choice(opcao_jogo)

print(f"Você escolheu: {opcao_usuario}")
print(f"O pc escolheu: {opcao_pc}\n")

if opcao_usuario == opcao_pc:
    print("Emapate!")
elif opcao_usuario == "pedra" and opcao_pc == "tesoura":
    print("Você ganhou")
elif opcao_usuario == "papel" and opcao_pc == "pedra":
    print("Você ganhou")
elif opcao_usuario == "tesoura" and opcao_pc == "papel":
    print("Você ganhou")
else:
    print("O pc ganhou")