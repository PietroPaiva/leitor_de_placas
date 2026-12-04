import cv2
import time

def iniciarWebcam(processarFrame, intervalo=2):
    webcam = cv2.VideoCapture(0)

    if not webcam.isOpened():
        print('Não foi possível acessar a webcam')
        return

    cv2.namedWindow('Webcam')
    ultimoProcessamento = 0

    while True:
        ret, frame = webcam.read()

        if not ret:
            print('Erro ao capturar imagem')
            break

        if time.time() - ultimoProcessamento >= intervalo:
            processarFrame(frame)
            ultimoProcessamento = time.time()

        cv2.imshow('Webcam', frame)

        if cv2.getWindowProperty('Webcam', cv2.WND_PROP_VISIBLE) < 1:
            break

        if cv2.waitKey(1) == 27:
            break

    webcam.release()
    cv2.destroyAllWindows()
    print('Webcam encerrada!')