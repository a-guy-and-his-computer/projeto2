from flask import Flask, jsonify

app = Flask(__name__)

usuarios = [{'id' : 1, 'nome': 'Aline'}, {'id' : 2, 'nome': 'Renoir'}]

@app.route("/")
def index():

    return jsonify(usuarios)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)