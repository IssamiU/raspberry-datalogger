import os
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import get_db
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "API Raspberry Datalogger rodando"
    })

@app.route("/readings", methods=["POST"])
def create_reading():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Body JSON não enviado"}), 400

    device_id = data.get("deviceId")
    temperature = data.get("temperature")
    humidity = data.get("humidity")

    if not device_id or temperature is None or humidity is None:
        return jsonify({
            "error": "Campos obrigatórios: deviceId, temperature, humidity"
        }), 400

    document = {
        "deviceId": device_id,
        "temperature": temperature,
        "humidity": humidity,
        "createdAt": datetime.utcnow()
    }

    db = get_db()
    result = db.readings.insert_one(document)

    return jsonify({
        "message": "Leitura salva com sucesso",
        "id": str(result.inserted_id)
    }), 201

@app.route("/readings", methods=["GET"])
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
