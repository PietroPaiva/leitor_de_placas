import requests

URL = 'http://localhost:3000/acesso'

def enviarPlaca(placa):
    try:
        resposta = requests.post(URL, json={'placa': placa}, timeout=5)
        return resposta.json()
    except requests.exceptions.RequestException:
        return None