inv = ["Poção", "Escudo", "Vazio", "Chave", "Vazio"]
novo_item = input("Digite o nome do novo item: ")
posicao = int(input("Digite a posição do novo item: "))

if inv[posicao] != "Vazio":
    decisao = input("Desseja substituir o item antigo? (s/n) ")
    if (decisao == "s") or (decisao == "sim") or (decisao == "si"):
        inv[posicao] = novo_item
        print("Item substituído com sucesso!")
    else:
        print("Não foi possível substituir o item! Tente novamente")
else:
     inv[posicao] = novo_item
     print("Novo item rmaendo com sucesso!")

for i in range(0, len(inv),1):
    print(inv[i])