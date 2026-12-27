#TURMA:
#Informática para internet 2026 1°M
#TURNO: Matutino
#DISCIPLINA: Introdução a Lógica de Programação
#DOCENTE: Danillo Martins

#Data de criação: 12/11/2026
#Última atulização: 17/12/2026
#Versão: 3.0.0w

import time
#VARIÁVEIS

nome = input("Digite o nome do seu jogador:  ")
quantidade_de_vidas = 7
pontuacao = 0
status_de_energia = 90
inv = ["Capa da invisibilidade", "Varinha de condão", "Poção azul da força", "Escudo protetor", "Espada poderosa", "Unicórnio mágico"]

#FIM VARIÁVEIS

#VISUAL

print("\n---------------------------------------------------------------------------------------------------------------------------------\n")
print("ROBLOX\n" .center(120))
print("---------------------------------------------------------------------------------------------------------------------------------\n")
print("Aperte ENTER para ir ao MENU\n" .center(120))

input()
print("---------------------------------------------------------------------------------------------------------------------------------\n")


print("Boas-Vindas!\n")

#FIM DO VISUAL

#SISTEMA

while True:
    print("-----------MENU-----------\n")
    print("1- Iniciar")
    print("2- Configurações")
    print("3- Sair\n")
    print("--------------------------")

    escolha = input("Escolha uma opção: ")
    print()

    match escolha:
        case "1":
            print("Iniciando o jogo...\n")
            time.sleep(1)
            #print("DICA: Colete os pacotes de dados pelo mapa para ganhar!\n") or print("DICA: Evite os firewalls, eles podem te fazer perder vidas!\n")
            break

        case "2":
            while True:
                print("Configurações:\n")
                print("ÁUDIO: 100%")
                print("GRÁFICOS: 100%")
                print("CONTROLES: W, A, S, D")
                pergunta = input("Deseja voltar ao menu principal? (sim/não): ").lower().strip()
                if pergunta == "sim" or pergunta == "ss" or pergunta == "s" or pergunta == "si":
                    break
                else:
                    continue

        case "3":
            print("Saindo do jogo...")
            time.sleep(2)
            exit()

        case _:
            print("Opção inválida! Tente novamente.\n")

#FIM DO SISTEMA

#MOVIMENTO/MAPA

move = [
    ["P", "F", ".", ".", "."],
    [".", ".", ".", "F", "."],
    ["F", "F", "F", "F", "."],
    [".", ".", ".", ".", "."],
    ["D", "F", "F", "F", "."]
]

linha_atual = 0
coluna_atual = 0


while quantidade_de_vidas > 0:

    for i in move:
        for n in i:
            print(n, end="\t")
        print()

    print("\nVidas:", quantidade_de_vidas)
    print("Pontuação:", pontuacao)

    comando = input("\nDigite W, A, S, D ou Q para sair: ").lower().strip()

    nova_linha = linha_atual
    nova_coluna = coluna_atual

    match comando:
        case "w":
            nova_linha -= 1

        case "a":
            nova_coluna -= 1

        case "s":
            nova_linha += 1

        case "d":
            nova_coluna += 1

        case "q":
            print("Saindo do jogo...")
            break

        case _:
            print("Comando inválido!")
            continue


    if nova_linha < 0 or nova_linha > 4 or nova_coluna < 0 or nova_coluna > 4:
        print("Você não pode sair do mapa!")
        continue
    destino = move[nova_linha][nova_coluna]

    if destino == "F":
        quantidade_de_vidas -= 1
        print("Você bateu em um firewall e perdeu uma vida!")

    elif destino == "D":
        i = input("Você encontrou uma capa da invisibilidade no chão! Deseja pegá-la? ").lower().strip()
        if i == "sim" or i == "ss" or i == "s" or i == "si":
            pontuacao += 100
            inv.append("Capa da invisibilidade")
            print("\nInventário:")
            for p in inv:
                print("[", p,"]\n")


            move[linha_atual][coluna_atual] = "."
            linha_atual = nova_linha
            coluna_atual = nova_coluna
            move[linha_atual][coluna_atual] = "P"


        print("\nMapa final:")

        for linha in move:
            for elemento in linha:
                print(elemento, end="\t")
            print()

        break

    elif destino == "S":
        print("Você chegou ao setor seguro! Vitória!")
        break

    else:
        move[linha_atual][coluna_atual] = "."
        linha_atual = nova_linha
        coluna_atual = nova_coluna
        move[linha_atual][coluna_atual] = "P"

#FIM DO MAPA

#SISTEMA DE RANKING

def salvar_pontuacao(nome_jogador, pontuacao, caminho_arquivo):
    with open("ranking.txt", "a", encoding="utf-8") as f:
        rank = f.write(f"{nome_jogador}, {pontuacao}\n")

def exibir_ranking(caminho_arquivo):
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        print("\n------------------RANKING------------------")

        for linha in f:
            nome, pontuacao = linha.strip().split(",")
            print(nome, "-", pontuacao, "pontos")

salvar_pontuacao(nome, pontuacao, "ranking.txt")
exibir_ranking("ranking.txt")

print("\nPontuação final:", pontuacao)
print("Vidas restantes:", quantidade_de_vidas)