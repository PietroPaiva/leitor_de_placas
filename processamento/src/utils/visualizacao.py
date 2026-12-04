import cv2

def desenharContornos(imagem, contornos):
    imagemContornada = imagem.copy()
    cv2.drawContours(imagemContornada, contornos, -1 ,(0, 255, 0), 2)
    return (imagemContornada)