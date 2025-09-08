import random

def busca_dados():
    """
    Simula a busca de dados, retornando None com uma probabilidade de 50%.
    """
    if random.random() > 0.5:
        return None
    return 'xxxxx'

def processa_dados(dados):
    """
    Processa os dados, formatando-os em uma string.
    """
    return f'Dados "{dados}" foram processados'

# Obtém os dados do banco de dados
dados_banco = busca_dados()

# Processa os dados se eles existirem, caso contrário, define o resultado como 'N/A'
if dados_banco is not None:
    dados_processados = processa_dados(dados_banco)
else:
    dados_processados = 'N/A'

print(f'Resultado: {dados_processados}')