import requests

resposta = requests.get("http://host.docker.internal:5000")

dados = resposta.json()

print("Usuários:")

for i in dados:
    print(f"{i['nome']}")