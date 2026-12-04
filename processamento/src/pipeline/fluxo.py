from pipeline.preprocessamento import converterCinza, reduzirRuido
from pipeline.bordas import detectarBordas
from pipeline.contornos import acharContornos

def executarPipeline(imagem):
    imagemCinza = converterCinza(imagem)
    imagemSuavizada = reduzirRuido(imagemCinza)
    imagemBordasSaturadas = detectarBordas(imagemSuavizada)
    contornos = acharContornos(imagemBordasSaturadas)

    etapas = {
        'cinza': imagemCinza,
        'suave': imagemSuavizada,
        'bordas': imagemBordasSaturadas
              }
    
    return(etapas , contornos)