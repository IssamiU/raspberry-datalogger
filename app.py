import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from database import save_reading, get_readings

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
            "message": "Leitura salva com sucesso",
            "id": str(inserted_id)
        }), 201

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

    except Exception as error:
        return jsonify({
            "error": "Erro interno ao salvar leitura",
            "details": str(error)
        }), 500

@app.route("/leituras", methods=["GET"])
def list_readings():
    readings = get_readings()

    return jsonify(readings), 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", 3000))
    app.run(host="0.0.0.0", port=port, debug=True)
