terra = [
    ["x", ".", ".",],
    [".", ".", ".",],
    [".", "T", ".",]
]
terra_2 = [
    [".", ".", ".",],
    [".", ".", ".",],
    [".", ".", ".",]
]

tesouro = terra[2][1]
armadilha = terra[0][0]

for linha in terra:
    for n in linha:
        print(n, end="\t")
    print()
p = input("Digite uma posição: ")

if p == tesouro:
    print("Parabéns! Você encontrou o tesouro!")
elif p == armadilha:
    print("Game Over")
else:
    print("Terra Vazia")