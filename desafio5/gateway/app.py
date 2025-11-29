from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/orders")
def indexPedidos():

    respostaPedidos = requests.get("http://host.docker.internal:8000")
    dadosPedidos = respostaPedidos.json()

    return jsonify(dadosPedidos)

@app.route("/users")
def indexUsuarios():

    respostaUsuarios = requests.get("http://host.docker.internal:5000")
    dadosUsuarios = respostaUsuarios.json()

    return jsonify(dadosUsuarios)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)