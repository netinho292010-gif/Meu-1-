import random

dano_total = 0

pg = int(input("Quantos golpes você quer acertar?"))

for acertos in range(1,pg + 1):
    dano = random.randint(5,15)
    dano_total += dano
    print(f"Quantidade de dano: {dano}")
print(f"Quantidade de dano total: {dano_total}")

"""import random

inv = ["Espada","Escudo","Capacete"]
for item in inv:
    print(f"{item}")"""