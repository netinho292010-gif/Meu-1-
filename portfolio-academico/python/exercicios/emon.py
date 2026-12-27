import time

nome = (input("Digite seu nome:")).upper()
emon = ""

for i in range(len(nome) -1, -1, -1):
    emon = emon + nome[i]
    print(emon)
    time.sleep(1)