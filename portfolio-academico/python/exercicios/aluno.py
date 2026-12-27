nome = input("Digite seu nome: ")
n1 =  input("Digite sua nota do 1° bimestre: ")
n2 = input("Digite sua nota do 2° bimestre: ")

def cads_aluno(nome, n1, n2):
    media = (n1 + n2) / 2
    dic = {
        "nome": nome,
        "media": media
    }
    return dic

def verific_sit(media, media_corte=6.0):
    if media >= media_corte:
        return "Aprovado"
    elif media <= 0:
        return "Você precisa fazer a prova final"
    else:
        return "Reprovado"

    print(f"Sua média é {media}. Parabéns {nome} você está {verific_sit}")