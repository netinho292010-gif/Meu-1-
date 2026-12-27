nome = input("Digite seu nome: ")
n1 = int(input("Digite sua nota do 1° bimestre: "))
n2 = int(input("Digite sua nota do 2° bimestre: "))

def calc_media(n1, n2):
    media = (n1 + n2) / 2
    return media

def verific_calc(media, media_corte=6.0):
    if media >= media_corte:
        return "Aprovado"
    
    elif media <= 0:
        return "Você irá precisar fazer a prova final"
    else:
        return "Reprovado"

media = calc_media(n1, n2)
print(f"Sua média é {media:2.1f}. Parabéns {nome}, você foi {verific_calc(media)}!")