import cv2

def acharContornos(imagemBordasSaturadas):
    contornos, hierarquia = cv2.findContours(imagemBordasSaturadas, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    return contornos