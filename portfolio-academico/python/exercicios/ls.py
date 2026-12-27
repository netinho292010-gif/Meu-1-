import time

contador = 10

while contador >= 0:
    print(f"\rTempo restante:{contador:02d} segundos", end="")
    time.sleep(1)
    contador = contador - 1

print("\n Boom!")
