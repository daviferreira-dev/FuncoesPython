print("------------- Ordenação de Listas ------------")
def Ordernar(numeros):
    for i in range(len(numeros)):
        for j in range(i+1, len(numeros)):
            if numeros[j] < numeros[i]:
                numeros[i], numeros[j] = numeros[j], numeros[i]
    return numeros

numeros = [5, 2, 9, 1, 7]
listaOrdenada = Ordernar(numeros)
print(f"A lista ordenada é {listaOrdenada}")   
