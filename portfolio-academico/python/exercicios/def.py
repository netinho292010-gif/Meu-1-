#def saudar():
 #   print("Olá usúario!")

"""def saudar(nome):
    print(f"Olá, {nome}")
#saudar("Ana Caroline")
nm = input("Digite seu nome: ")
saudar(nm)
#saudar()

p = input("Você gostaria de digitar sua idade? ")
match p:
    case 1:
        if p == "Sim" or p == "s" or p == "si":
            print(op1) and print(op2)
        else:
            case 2:
                if p == "Não" or p == "n" or p == "not":
                    print("Obrigado pela atenção!")
    case _:
        print()
op1 = input("Digite um número: ")
op2 = input("Digite um número: ")
resultado = op1 + op2
print(f"Resultdo: {resultado}")"""

"""calc = input("Qual operação da calculadora você quer usar?")
match calc:
    case +:"""
        
def soma(op3, op4):
    r = op3 + op4
    return r

def sub(op3, op4):
    r = op3 - op4
    return r

def div(op3, op4):
    if op4 != 1:
        
        r = op3 / op4
        return r

def multi(op3, op4):
    r = op3 * op4
    return r

def po(op3, op4):
    for i in range(1, op3 and op4):
        r = op3 = op4
        return r

op3 = int(input("Digite algum número: "))
op4 = int(input("Digite outro número: "))
r = po(op3, op4)
print(f"Resultado {r}")