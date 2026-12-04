import cv2

def converterCinza(imagem):
    imagemCinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    return (imagemCinza)

def aplicarBlur(imagemCinza):
    imagemSuavizada = cv2.GaussianBlur(imagemCinza, (5, 5), 0)
    return (imagemSuavizada)

def aplicarBilateral(imagemCinza):
    imagemSuavizada = cv2.bilateralFilter(imagemCinza, 11, 17, 17)
    return (imagemSuavizada)

def reduzirRuido(imagemCinza):
    imagemComBlur = aplicarBlur(imagemCinza)
    imagemSuavizada = aplicarBilateral(imagemComBlur)
    return(imagemSuavizada)

   