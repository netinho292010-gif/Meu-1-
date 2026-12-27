import random
import time

dano_total = 0
limite_ataques = 5

for ataque in range(1, limite_ataques + 1):
    i = input("Pressione a tecla enter para atacar: ")
    danos = random.choice([0, 300, 25, 12, 3])
    dano_total += danos
    print(f"Ataque {ataque}/{limite_ataques} realizado: {danos:02d} de dano infligido")
    time.sleep(1)
    print(f"Dano total: {dano_total:03d}")

    if dano_total >= 100:
        print("\nVocê derrotou o chefão")
        break
else:
    print(f"\nLimite de {limite_ataques} ataques atingido.")