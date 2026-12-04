import cv2

def localizarPlaca(imagem, contornos):
    alturaImg, larguraImg = imagem.shape[:2]
    areaMinima = 0.001 * alturaImg * larguraImg   

    candidatos = []

    for contorno in contornos:
        perimetro = cv2.arcLength(contorno, True)
        aproximado = cv2.approxPolyDP(contorno, 0.018 * perimetro, True)

        if len(aproximado) != 4:          
            continue

        x, y, l, a = cv2.boundingRect(aproximado)
        if a == 0:
            continue

        proporcao = l / a
        area = l * a

        if 2 <= proporcao <= 5 and area >= areaMinima:
            candidatos.append((area, x, y, l, a))

    if not candidatos:
        return None

    candidatos.sort(reverse=True)       
    area, x, y, l, a = candidatos[0]
    return imagem[y:y + a, x:x + l]     