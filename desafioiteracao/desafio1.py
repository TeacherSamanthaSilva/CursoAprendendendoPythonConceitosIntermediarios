import itertools

def retorna_intercalado(lista1, lista2):
    resultado = []
    for valor1, valor2 in itertools.zip_longest(lista1, lista2, fillvalue=None):
        if valor1 is not None:
            resultado.append(valor1)
        if valor2 is not None:
            resultado.append(valor2)
    return resultado

L1 = [1, 2, 3]
L2 = ['a', 'b', 'c', 'd', 'e']
resultado = retorna_intercalado(L1, L2)
print(resultado)
