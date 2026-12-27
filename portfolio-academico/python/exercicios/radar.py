campo = [
    [0, 1, 0],
    [0, 0, 0],
    [0, 0, 1]
]

for linha in campo:
    for n in linha:
        print(n, end="\t")
    print()

"""for i in range(1,4):
    for k in range(1,4):
        print(f"{i}x{k}={i*k}", end="\t")
    print()"""