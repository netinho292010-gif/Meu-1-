nomes = []

try:
    with open("alunos.txt", "r", encoding="utf-8") as f:
        for linha in f:
            nomes.append(linha.split(",")[0].strip().lower())
except FileNotFoundError:
        pass

qn = int(input("Digite a quantidade de alunos que deseja cadastrar: "))

cadastrados = 0
with open("alunos.txt", "a", encoding="utf-8") as f:
            while cadastrados < qn:
                nm = input(f"Digite o nome do {cadastrados+1}° aluno: ").strip()

                if nm.lower() in nomes:
                    print("Aluno já cadastrado!")
                    continue

                nt = float(input(f"Digite a nota do {cadastrados+1}° aluno: "))

                nomes.append(nm.lower())
                f.write(f"{nm}, {nt}\n")
                cadastrados +=1
                print()