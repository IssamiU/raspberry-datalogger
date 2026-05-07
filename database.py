import os
from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")
mongo_db = os.getenv("MONGO_DB")

client = MongoClient(mongo_uri)
db = client[mongo_db]

def get_db():
    return db

def save_reading(data):
	temperature = data.get("temperature")
	humidity = data.get("humidity")

	if temperature is None or humidity is None:
		raise ValueError("Campos obrigatórios: temperature, humidity")

	document = {
		"devideId": data.get("deviceId","DHT11-001"),
		"temperature": temperature,
 		"humidity": humidity,
		"createdAt": datetime.utcnow()
		}

	db = get_db()
	result = db.readings.insert_one(document)

	return result.inserted_id

