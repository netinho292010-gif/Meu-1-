import random
import time

print("=" * 40)
print("⚔️  BEM-VINDO AO DESAFIO DO CHEFÃO ⚔️")
print("=" * 40)
print()

# --- Configuração Inicial ---
hp_chefao = 100
turnos = 0

print(f"Um Dragão apareceu! HP do Chefão: {hp_chefao}\n")

# --- Laço Principal de Repetição ---
# O jogo continua ENQUANTO o HP do chefão for maior que zero
while hp_chefao > 0:
    turnos = turnos + 1  # ou turnos += 1 (contador)

    print(f"--- TURNO {turnos} ---")
    
    # Entrada de dados do jogador
    print("Escolha seu ataque:")
    print("1 - Ataque Rápido (Espada)")
    print("2 - Magia de Fogo")
    opcao = input("Digite o número da sua ação: ")

    # Lógica do Ataque e Sorteio de Dano
    if opcao == "1":
        dano = random.randint(10, 20)
        print(f"\nVocê desferiu um golpe de espada! Dano: {dano}")
    elif opcao == "2":
        dano = random.randint(5, 30)  # Mais arriscado, pode dar pouco ou muito dano
        print(f"\nVocê lançou uma Bola de Fogo! Dano: {dano}")
    else:
        dano = 0
        print("\nVocê se atrapalhou nos comandos e errou o ataque! Dano: 0")

    # Atualização da vida do chefão (acumulador)
    hp_chefao = hp_chefao - dano

    # Garantir que a vida não exiba valores negativos no terminal
    if hp_chefao < 0:
        hp_chefao = 0

    print(f"HP restante do Chefão: {hp_chefao}")
    print("-" * 30)

    # Pausa dramática de 1.5 segundos para dar clima de jogo
    time.sleep(1.5)
    print()

# --- Fim do Laço / Tela de Vitória ---
print("🎉 " * 10)
print(f"VI TÓ RI A! O Dragão foi derrotado em {turnos} turnos!")
print("🎉 " * 10)