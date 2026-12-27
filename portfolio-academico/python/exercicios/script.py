with open("notas.txt", "r", encoding="utf-8") as t:
    texto = t.readlines()
    soma = 0
    for linha in texto:
        lista = linha.split(",")
        soma = soma + float(lista[1])
    media = soma / 3

print(f"Média = {media:.2f}")