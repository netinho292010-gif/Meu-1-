import os
if os.path.exists("alunos.txt"):
    os.remove("alunos.txt")
else:
    print("Este arquivo não existe!")