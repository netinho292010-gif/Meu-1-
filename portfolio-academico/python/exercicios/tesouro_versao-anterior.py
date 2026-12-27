terra = [
    [".", "t", "."],
    [".", ".", "."],
    [".", "x", "."]
]

t = terra[0][1]
x = terra[0][2]
tesouro = t and x
i = int(input("Digite alguma linha para encontar o tesouro: "))

for linha in terra:
    for coluna in linha:
        print(f"{coluna}", end="\t")
    print()
    if terra[0][1] == "t":
        print("Tesouro encontrado!")
        break
    elif terra[0][2] == "x":
        print("Tesouro encontrado!")
        break
    else:
       print("Terra vazia!")