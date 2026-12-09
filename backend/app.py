from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/api/profilo")
def profilo():
    return jsonify({
        "nome": "Angelo Franco",
        "ruolo": "studente di informatica",
        "linguaggi": ["Python", "TypeScript", "SQL"],
    })


@app.get("/api/saluto/<path:nome>")
def saluto(nome):
    return jsonify({"messaggio": f"Ciao, {nome}!"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
