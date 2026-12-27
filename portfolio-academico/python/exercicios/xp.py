import random

xp_acumulado = 0

for i in range(3):
    xp = random.randint(20,50)
    xp_acumulado += xp
    print(f"XP ganho: {xp}")

print(f"Total do seu xp:{xp_acumulado}")