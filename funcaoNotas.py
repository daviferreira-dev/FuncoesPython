def media(notas):
    total = sum(notas)
    media = total / len(notas)
    return media
def statusMedia(media):
    if media >= 7:
        return "Aprovado"
    return "Reprovado"
notas = [7.5, 8.0, 6.5, 9.0]
media = media(notas)
situacao = statusMedia(media)
print(f"A média é {media} e voce está {situacao}")