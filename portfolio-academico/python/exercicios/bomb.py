"""import time

contador = 10

while contador >= 0:
    print(f"\rTempo restnte:{contador:02d} segundos", end="")
    time.sleep(1)
    contador = contador - 1

print("\n Boom!")"""

import time 

contador = 10
for contador in range (10,0,-1):
    print(f"Tempo restante: {contador} segundos")
    time.sleep(1)
print("Em vez de fazer cathau, vai fazer CABUUUM!!!")