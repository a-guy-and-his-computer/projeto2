import time
import requests

print("Criando o cliente...")

while True:
    try:
        url = "http://server"

        respostaServidor = requests.get(url)

        print(f"Acessando: {url} | Status: {respostaServidor.status_code}")

    except Exception as e:
        print(f"Erro ao conectar ao servidor! {e}")
    
    time.sleep(2)
