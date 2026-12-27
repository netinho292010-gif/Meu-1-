print("hp_héroi = 50")
print("possui_poção = true")

print("1 - Atacar com espada")
print("2 - Usar poção de cura")
print("3 - Fugir a batalha")

golpe = int(input("Digite o valor do dado (1 a 20):"))
match golpe:
    case 1:
        if golpe >= 12:
            print("Ataque certeiro! Você causou 15 de dano ao monstro.")
        else:
            print("Você errou o golpe!")   
