from flask import Flask, jsonify

app = Flask(__name__)

pedidos = [{'id': 1, 'item': 'quadro', 'preco': 65.00}, {'id': 2, 'item': 'kit de tinta', 'preco': 80.00}]

@app.route("/")
def index():

    return jsonify(pedidos)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000)