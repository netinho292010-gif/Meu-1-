n1 = float(input("Digite o primeiro número:"))
n2 = float(input("Digite o segundo número:"))
operacao = input("Digite sua operação +,-,*,/:")

match operacao:
	case "+":
		print("resultado", n1 + n2)
	case "-":
		print("resultado", n1 - n2)
    case "*":
		print("resultado", n1 * n2)
        if n2 == 0:
            
        else
            print("reultado", n1 / n2)
    case_:
        print("operacao invalida") 