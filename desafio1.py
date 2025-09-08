valores = [1, 2, 3, 5, 10]

# Por compreensão de lista
quadrados_maiores_que_tres = [valor ** 2 for valor in valores if valor > 3]
print(quadrados_maiores_que_tres)
# output: [25, 100]
# Por map e filter
quadrados_maiores_que_tres = list(map(lambda x: x**2, filter(lambda x: x > 3, valores)))
print(quadrados_maiores_que_tres)
# output: [25, 100]