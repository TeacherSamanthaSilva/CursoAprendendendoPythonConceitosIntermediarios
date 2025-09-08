gostam_programacao = {'Ricardo', 'Roberto', 'Pedro', 'Vinicius'}
gostam_futebol = {'Mateus', 'Roberto', 'Paulo', 'Vinicius'}
estudam_asimov = {'Ricardo', 'Mateus', 'Paulo', 'Pedro'}
# Usando métodos de conjuntos
resultado = gostam_programacao.intersection(estudam_asimov).difference(gostam_futebol)
# Usando operadores de conjuntos
resultado = (gostam_programacao | estudam_asimov) - gostam_futebol
print(resultado)
# output: {'Pedro', 'Ricardo'}