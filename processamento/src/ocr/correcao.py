def escolherPlaca(resultado):
    for coordenadas, texto, confianca in resultado:
        if (len(texto) == 7):
            return texto


def corrigirPlaca(texto):
    letraParaNumero = {'Z': '2', 'O': '0', 'I': '1', 'S': '5', 'B': '8', 'T': '1'}
    lista = list(texto)

    for posicao in [3, 5, 6]:
        if lista[posicao] in letraParaNumero:
            lista[posicao] = letraParaNumero[lista[posicao]]

    return ''.join(lista)