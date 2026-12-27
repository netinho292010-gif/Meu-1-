# TURMA:
# Informática para Internet 2026 1°M
# TURNO: Matutino
# DISCIPLINA: Introdução à Lógica de Programação
# DOCENTE: Danillo Martins


# Data de criação: 12/11/2026
# Última atualização: 13/11/2026
# Versão: 1.0.2


import time


nome = "Scooby-Doo"
quantidade_de_vidas = 7
pontuacao = 1000
status_de_energia = 90


inv = [
    "Capa da invisibilidade",
    "Varinha de condão",
    "Poção azul da força",
    "Escudo protetor",
    "Espada poderosa",
    "Unicórnio mágico"
]


move = [
    [".", ".", "P", ".", "."],
    [".", ".", "S", "S", "S"],
    ["F", "F", "F", ".", "S"],
    [".", ".", ".", "S", "S"],
    ["D", "S", "S", "S", "."]
]




def mostrar_inventario():
    print("\n----- INVENTÁRIO -----")


    for item in inv:
        print("-", item)




def mostrar_mapa():
    print("\n----- MAPA -----")


    for linha in move:
        for celula in linha:
            print(celula, end="\t")
        print()




def mostrar_mapa_while():
    print("\n----- MAPA COM WHILE -----")


    linha = 0


    while linha < len(move):
        coluna = 0


        while coluna < len(move[linha]):
            print(move[linha][coluna], end="\t")
            coluna += 1


        print()
        linha += 1




def alterar_posicao():
    try:
        linha = int(input("Digite a linha (0 a 4): "))
        coluna = int(input("Digite a coluna (0 a 4): "))


        if 0 <= linha < 5 and 0 <= coluna < 5:


            if move[linha][coluna] == "F":
                print("Essa posição contém um firewall!")


            else:
                for l in range(len(move)):
                    for c in range(len(move[l])):
                        if move[l][c] == "P":
                            move[l][c] = "."


                move[linha][coluna] = "P"


                print("Posição alterada com sucesso!")


        else:
            print("Coordenadas inválidas!")


    except ValueError:
        print("Digite apenas números!")




def iniciar_jogo():
    global quantidade_de_vidas
    global pontuacao
    global status_de_energia


    if quantidade_de_vidas < 3:
        print("Você não tem vidas suficientes para iniciar!")
        return


    print("\nIniciando o jogo...")
    time.sleep(2)


    resposta = input(
        "\nVocê encontrou uma capa da invisibilidade "
        "no chão! Deseja pegá-la? "
    ).lower().strip()


    if resposta in ["sim", "s", "ss"]:


        item = "Capa da invisibilidade"


        if item not in inv:
            inv.append(item)
            print("Capa adicionada ao inventário!")


        else:
            print("Você já possui esse item!")


    mostrar_inventario()
    mostrar_mapa()


    print("\nPontuação:", pontuacao)
    print("Energia:", status_de_energia)
    print("Vidas:", quantidade_de_vidas)


    while True:
        print("\n----- MENU DO JOGO -----")
        print("1 - Mostrar mapa")
        print("2 - Mostrar inventário")
        print("3 - Alterar posição")
        print("4 - Mostrar mapa com while")
        print("5 - Voltar ao menu principal")


        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite uma opção válida!")
            continue


        match opcao:
            case 1:
                mostrar_mapa()


            case 2:
                mostrar_inventario()


            case 3:
                alterar_posicao()
                mostrar_mapa()


            case 4:
                mostrar_mapa_while()


            case 5:
                break


            case _:
                print("Opção inválida!")




while True:


    print("\n----------- MENU -----------")
    print("1 - Iniciar")
    print("2 - Configurações")
    print("3 - Sair")
    print("----------------------------")


    try:
        escolha = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite um número válido!")
        continue


    match escolha:


        case 1:
            iniciar_jogo()


        case 2:
            print("\n----- CONFIGURAÇÕES -----")
            print("Nome do personagem:", nome)
            print("Vidas:", quantidade_de_vidas)
            print("Pontuação:", pontuacao)
            print("Energia:", status_de_energia)


        case 3:
            print("Saindo do jogo...")
            time.sleep(2)
            break


        case _:
            print("Escolha uma opção válida!")


