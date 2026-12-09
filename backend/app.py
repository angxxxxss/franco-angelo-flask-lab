from pathlib import Path
from math import isfinite

import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})


FILE_CSV = Path(__file__).parent / "dati.csv"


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


@app.get("/api/dati")
def dati():
    df = pd.read_csv(FILE_CSV, dtype={"citta": "string", "regione": "string"}).fillna({"citta": "", "regione": "", "popolazione": 0})
    return jsonify(df.to_dict(orient="records"))


@app.post("/api/media")
def media():
    corpo = request.get_json(silent=True)
    if not isinstance(corpo, dict) or "voti" not in corpo:
        return jsonify({"errore": "Invia un oggetto JSON con il campo voti."}), 400
    voti = corpo["voti"]
    if not isinstance(voti, list) or not voti:
        return jsonify({"errore": "voti deve essere una lista non vuota."}), 400
    # bool è una sottoclasse di int in Python, ma non è un voto numerico.
    try:
        validi = all(type(v) in (int, float) and isfinite(v) for v in voti)
        risultato = sum(v / len(voti) for v in voti) if validi else float("nan")
    except (OverflowError, ValueError):
        risultato = float("nan")
    if not isfinite(risultato):
        return jsonify({"errore": "Inserisci soltanto numeri finiti."}), 400
    return jsonify({"media": round(risultato, 2), "quanti": len(voti)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
