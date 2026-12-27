print("-----Menu-----")
print("1 - Verificar Combustivel")
print("2 - Ativar escudo de proteção")
print("3 - Modo de auto-destruição")
print("--------------")
opção = int(input("Escolha uma opção:"))

match opção:
   case 1:    
        print ("Nível de combustível:")
        combustível = int(input("Digite a quantidade de combustível:"))
        if combustível >= 20:
            print("Nível de combustível seguro")
        else:
                print("ALERTA!: Combustível em nível crítico")
   case 2:    
        print ("Ativando modo de proteção")
        meteoros = int(input("Há meteoros por perto?:")) .lower()
        if "sim":
            print("Escudo ativado")
        else:
            print("Nada acontece")
        dano == 100
        if  dano >= 100:
            print("Escudo quebrado")
        else: 
                print("Escudo 100%")
   case 3:    
        print ("Ativando modo de auto_destruição........")
   case_:
        print("Opção inválida")
        