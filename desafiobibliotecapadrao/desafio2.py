import datetime

def diff_tempo(inicio, fim):
    formato = '%H:%M:%S'
    dt_inicio = datetime.datetime.strptime(inicio, formato)
    dt_fim = datetime.datetime.strptime(fim, formato)
    delta = dt_fim - dt_inicio
    delta_seconds = delta.total_seconds()

    # Calculando "manualmente" cada elemento
    h = delta_seconds // 3600
    m = (delta_seconds % 3600) // 60
    s = delta_seconds % 60
    return f'{int(h)}:{int(m)}:{int(s)}'

    # Se quiser usar a versão automática, comente o return acima e descomente abaixo:
    # return str(delta)

inicio = '08:34:21'
fim = '13:55:09'
diff = diff_tempo(inicio, fim)
print(diff)
