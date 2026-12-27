import time

nome = (input("Nome completo:")).upper()
nome_invertido = ""

for i in range(len(nome) -1, -1, -1):
    nome_invertido = nome_invertido + nome[i]
    print(nome_invertido)
    time.sleep(1)
