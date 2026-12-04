import cv2

def detectarBordas(imagem):
    imagemBordasSaturadas = cv2.Canny(imagem, 50 , 150)
    return (imagemBordasSaturadas)