import random
import time

dano_total = 0
atk = 5

for ataque in range(1, atk + 1):
    i = input("Pressione a tecla enter para atacar.")
    danos = random.choice([ 0,12,15,300,17,30,5,0,1,18])
    dano_total += danos
    print(f"Ataque {ataque}/{atk} realizado: {danos:02d} de dano infligido")
    time.sleep(1)
    print(f"Dano total:{dano_total:03d}")
    if dano_total >= 100:
        print("\n Você derrotou o chefão")
        break
    else:
        print(f"\nLimite de {atk} ataques atingidos")