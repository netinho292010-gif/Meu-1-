# 1. Criamos a sala do cinema (uma matriz 3x4 cheia de lugares Livres)
"""cinema = [
    ["Livre", "Livre", "Livre", "Livre"],  # Fileira 0
    ["Livre", "Livre", "Livre", "Livre"],  # Fileira 1
    ["Livre", "Livre", "Livre", "Livre"]   # Fileira 2
]

# 2. O cliente escolhe a Fileira 1, Poltrona 2 e compra o ingresso
# Vamos mudar o status dessa poltrona para "Ocupado"
cinema[1][2] = "Ocupado"

# 3. Vamos mostrar na tela como ficou a sala do cinema
print("--- MAPA DA SALA DO CINEMA ---")
for fileira in cinema:
    print(fileira)"""

sala = [
    ["Livre", "Livre", "Livre", "Livre", "Livre", "Livre" ],
    ["Livre", "Livre", "Livre", "Livre", "Livre", "Livre" ],
    ["Livre", "Livre", "Livre", "Livre", "Livre", "Livre" ],
    ["Livre", "Livre", "Livre", "Livre", "Livre", "Livre" ],
    ["Livre", "Livre", "Livre", "Livre", "Livre", "Livre" ],
    ["Livre", "Livre", "Livre", "Livre", "Livre", "Livre" ]
]
sala[5][4] = "Ocupado"
print("-----MAPA DE SALA-----")
for fileira in sala:
    print(fileira)