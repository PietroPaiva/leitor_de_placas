import warnings
warnings.filterwarnings('ignore')

import time
from utils.webcam import iniciarWebcam
from pipeline.fluxo import executarPipeline
from pipeline.recorte import localizarPlaca
from ocr.leitura import lerTextos
from ocr.correcao import escolherPlaca, corrigirPlaca
from api.cliente import enviarPlaca

ultimoEnvio = {}  
COOLDOWN = 30    
 
def podeEnviar(placa):
    agora = time.time()
    if placa in ultimoEnvio and agora - ultimoEnvio[placa] < COOLDOWN:
        return False
    ultimoEnvio[placa] = agora
    return True

def processarFrame(imagem):
    etapas, contornos = executarPipeline(imagem)
    placaRecortada = localizarPlaca(imagem, contornos)

    if placaRecortada is None:
        return

    resultado = lerTextos(placaRecortada)
    placa = escolherPlaca(resultado)

    if not placa:
        return

    placaCorrigida = corrigirPlaca(placa)
    print(placa, placaCorrigida)

    if not podeEnviar(placaCorrigida):
        return

    resposta = enviarPlaca(placaCorrigida)
    if resposta is None:
        print('Backend fora do ar')
    else:
        print(resposta)

iniciarWebcam(processarFrame)