import easyocr

leitor = easyocr.Reader(['en'], gpu=False)

def lerTextos(imagem):
    resultado = leitor.readtext(imagem)
    return resultado