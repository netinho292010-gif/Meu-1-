p = input("Qual operação deseja usar? (soma, subtrção, multiplicação, divisão ou potenciação):  ").strip().lower()
operacoes = {
    "soma": "soma",
    "subtração": "subtração",
    "sub": "subtração",
    "multiplicação": "multiplicação",
    "mult": "multiplicação",
    "divisão": "divisão",
    "div": "divisão",
    "potenciação": "potenciação",
    "po": "potenciação",
}
if p not in operacoes:
    print("Operação não registrada no sistema.")
else:
    op1 = float(input("Digite o 1° número: "))
    op2 = float(input("Digite o 2° número: "))

    match p:
        case "soma":
            def soma(op1, op2):
                r = op1 + op2
                return r
        case "subtração" | "sub":
            def sub(op1, op2):
                r = op1 - op2
                return r
        case "multiplicação" | "mult":
            def mult(op1, op2):
                r = op1 * op2
                return r
        case "divisão" | "div":
            def div(op1, op2):
                r = op1 / op2
                if op2 != 0:
                    return r
                else:
                    return "Não é possível dividir por zero"

        case "potenciação" | "po":
            def po(op1, op2):
                if not op2.is_integer() or op2 < 0:
                    return "Use um expoente inteiro não negativo."

                resultado = 1   
                for i in range(int(op2)):
                    resultado = resultado * op1
                return resultado

        case _:
            print("Nada acontece")
r = eval(f"{p}({op1}, {op2})") 
print(f"Resultado: {r}")