# 1. Cria o tabuleiro 3x3 inicialmente vazio (com espaços em branco)
tabuleiro = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

jogador_atual = "X"
jogadas = 0

print("--- JOGO DA VELHA INTERATIVO ---")
print("Para jogar, digite a linha e a coluna (de 0 a 2).\n")

# O jogo roda em um loop até dar 9 jogadas (limite do tabuleiro)
while jogadas < 9:
    # Mostra o tabuleiro formatado de um jeito bonito
    print("\n")
    for linha in tabuleiro:
        print(" | ".join(linha))
        print("-" * 9)
    
    # Pede a jogada para o jogador da vez
    print(f"Vez do jogador [{jogador_atual}]")
    
    try:
        linha = int(input("Escolha a linha (0, 1 ou 2): "))
        coluna = int(input("Escolha a coluna (0, 1 ou 2): "))
        
        # Valida se a posição existe e se está livre
        if linha not in [0, 1, 2] or coluna not in [0, 1, 2]:
            print("Posição inválida! Escolha números de 0 a 2.")
            continue
            
        if tabuleiro[linha][coluna] != " ":
            print("Essa posição já está ocupada! Tente outra.")
            continue
            
    except ValueError:
        print("Por favor, digite apenas números inteiros!")
        continue

    # 2. Guarda a jogada na nossa estrutura bidimensional
    tabuleiro[linha][coluna] = jogador_atual
    jogadas += 1

    # 3. Lógica para verificar se o jogador atual ganhou
    ganhou = False
    
    # Verifica linhas e colunas ao mesmo tempo
    for i in range(3):
        if tabuleiro[i][0] == tabuleiro[i][1] == list(tabuleiro[i])[2] == jogador_atual:  # Linhas
            ganhou = True
        if tabuleiro[0][i] == tabuleiro[1][i] == tabuleiro[2][i] == jogador_atual:  # Colunas
            ganhou = True
            
    # Verifica as duas diagonais
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] == jogador_atual:
        ganhou = True
    if tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] == jogador_atual:
        ganhou = True

    # Se ganhou, encerra o jogo
    if ganhou:
        print("\n")
        for l in tabuleiro:
            print(" | ".join(l))
        print(f"\n Parabéns! O jogador [{jogador_atual}] VENCEU o jogo!")
        break

    # Alterna o jogador para a próxima rodada
    jogador_atual = "O" if jogador_atual == "X" else "X"

else:
    # Se o loop terminar sem nenhum 'break', significa que deu empate
    print("\nDeu velha! O jogo empatou.")
