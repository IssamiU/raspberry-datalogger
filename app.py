import os
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import get_db
from database import save_reading
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "API Raspberry Datalogger rodando - TheDevs"
    })

@app.route("/leituras", methods=["POST"])
def create_reading():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Body JSON não enviado"}), 400

    try:
	inserted_id = save_reading(data)

   return jsonify({
       "message": "Leitura salva com Sucesso",
       "id": str(inserted_id)
  }), 201

  except ValueError as error:
      return jsonify({
          "error": "Erro interno ao salvar leitura",
          "details": str(error)
  }), 500

@app.route("/leituras", methods=["GET"])
def list_readings():
    db = get_db()

    readings = list(
        db.readings
        .find()
        .sort("createdAt", -1)
        .limit(50)
    )

    for reading in readings:
        reading["_id"] = str(reading["_id"])

    return jsonify(readings)

if __name__ == "__main__":
    port = int(os.getenv("PORT", 3000))
    app.run(host="0.0.0.0", port=port, debug=True)
