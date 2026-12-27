import random
HP_herói = 100
HP_monstro = 80
 
possui_pocao = True

while HP_heroi > 0 and HP_monstro > 0:
    (input("Escolha uma opção:"))
    print("1 - Caminhar")
    print("2 - Entrar na caverna")
    opcao = (input("Escolha uma opção:")).strip()
    if opcao == "2":

print("Você encontrou um monstro na caverna🏔️🕳")

batalha = (input("Aceita batalhar com ele?")).lower().strip()
match batalha:
case "sim":
        print("Entra em modo de batalha⚔️\n")
    else:
        print("Você foge🏃🏻‍♂️")  
modo_de_batalha = (input("Digite sua escolha(ou digite atacar)")).strip()
        print("1 - Atacar")
    if modo_de_batalha == "1" or modo_de_batalha.lower() == "Atacar":
        dano = random.radint(15,30)
hp_herói -= "dano":
        print(f"\nVocê atacou o monstroe causou{dano}de dano!")
        print(f"HP do monstro: {HP_monstro}/80")
    if HP_monstro <="0":
        print("🎉Você derrotou o monstro🎉")
    else:
        print("O monstro se esquivou do ataque, prepare-se para o contra-ataque")
    else:
        print("Opção inválida! Você hesitou e o monstro te atacou")
    else:
        print("Você foge")
        