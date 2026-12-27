import random

radar = [
    [0, 1, 0],
    [0, 0, 0],
    [0, 1, 0]
]

inimigos = 0
for i in range(len(radar)):
    for j in range(len(radar[i])):
        radar[i][j] = random.randint(0,1)

for linha in radar:
    for coluna in linha:
        if coluna == 1:
            inimigos += 1
print(f"Total de inimigos detectados: {inimigos}")