from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)

CORS(app)


# ==========================
# BANCO TEMPORÁRIO
# ==========================

livros = [

    {
        "id": 1,
        "titulo": "Dom Casmurro",
        "autor": "Machado de Assis"
    },

    {
        "id": 2,
        "titulo": "O Hobbit",
        "autor": "J. R. R. Tolkien"
    }

]


# ==========================
# GET
# ==========================

@app.route("/livros", methods=["GET"])
def listar_livros():

    titulo = request.args.get("titulo")

    if titulo:

        resultado = [

            livro for livro in livros

            if titulo.lower() in
            livro["titulo"].lower()

        ]

        return jsonify(resultado)

    return jsonify(livros)


# ==========================
# POST
# ==========================

@app.route("/livros", methods=["POST"])
def cadastrar_livro():

    dados = request.json

    novo_livro = {

        "id": len(livros) + 1,

        "titulo": dados["titulo"],

        "autor": dados["autor"]

    }

    livros.append(novo_livro)

    return jsonify(novo_livro)


# ==========================
# PUT
# ==========================

@app.route("/livros/<int:id>", methods=["PUT"])
def atualizar_livro(id):

    dados = request.json

    for livro in livros:

        if livro["id"] == id:

            livro["titulo"] = dados["titulo"]

            livro["autor"] = dados["autor"]

            return jsonify(livro)

    return jsonify({
        "erro": "Livro não encontrado"
    }), 404


# ==========================
# DELETE
# ==========================

@app.route("/livros/<int:id>", methods=["DELETE"])
def remover_livro(id):

    global livros

    livros = [

        livro for livro in livros

        if livro["id"] != id

    ]

    return jsonify({
        "mensagem": "Livro removido"
    })


# ==========================
# EXECUÇÃO
# ==========================

app.run(
    host="0.0.0.0",
    port=3000,
    debug=True
)