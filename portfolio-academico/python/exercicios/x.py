"""x = 10 

def testar_escopo():
    y = 5
    print(f"Variáveis x=(10) e y=(5)")

testar_escopo()
print(f"Variável x=(10)")"""

def calc_desconto(preco, percentual=10):
    desconto = preco * (percentual/100)
    preco_final = preco - desconto
    return preco_final

print(calc_desconto(150))
print(calc_desconto(150, 35))