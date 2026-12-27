import random
import time

print("=" * 40)
print("BEM - VINDO AO DEAFIO DO CHEFÃO")
print("=" * 40)
print()

hp_chefao = 100
turnos = 0

print(f"um dragão apareceu! HP do chefão: {hp_chefao}\n")

while hp_chefao > 0:
    turnos = turnos +1

    print(f"--- TURNO {turnos} ---")
    print("Escolha seu ataque")
    print("1 - Ataque rápido (Espada)")
    print("2 - Magia de fogo")
    opcao = input("Digite o número  sua ação:")

    if opcao == "1":
        dano = random.randint(10,20)
        print(f"\n Você desferiu um golpe e espada! Dano: {dano}")
    elif opcao == "2":
        dano = random.randint(5,30)
        print(f"\nVocê lançou uma bola de fogo! Dano: {dano}")
       
golpes = 3
        if golpes <= 3:
    print("Você ainda pode atacar!")
    elif:
        print("Você não pode mais atacar")
    else:
        dano = 0
        print(f"\n Você se atrapalhou nos comandos e errou o ataque! Dano: 0")
        hp_chefao = hp_chefao - dano

        if hp_chefao < 0:
            hp_chefao = 0

        print(f"HP restante do chefão: {hp_chefao}")
        print("-" * 30)

        time.sleep(1.5)
        print()

print("🎉" * 10)
print(f"VI TÓ RI A! O dragão foi derrotado em {turnos} turnos!")
print("🎉" * 10)