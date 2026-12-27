idade = int(input("Digite sua idade: "))

def verificar_idade(idade):
    if idade >= 18:
        return True
    else:
        return False
    
if verificar_idade(idade):
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")