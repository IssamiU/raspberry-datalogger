import os
import json
from datetime import datetime
import redis
from dotenv import load_dotenv

load_dotenv()

redis_host = os.getenv("REDIS_HOST", "localhost")
redis_port = int(os.getenv("REDIS_PORT", 6379))
redis_db = int(os.getenv("REDIS_DB", 0))

client = redis.Redis(
    host=redis_host,
    port=redis_port,
    db=redis_db,
    decode_responses=True
)

def get_db():
    return client

def save_reading(data):
    temperature = data.get("temperature")
    humidity = data.get("humidity")

    if temperature is None or humidity is None:
        raise ValueError("Campos obrigatórios: temperature, humidity")

    document = {
        "deviceId": data.get("deviceId", "DHT11-001"),
        "temperature": temperature,
        "humidity": humidity,
        "createdAt": datetime.utcnow().isoformat()
    }

    db = get_db()

    reading_id = db.incr("readings:id")
    document["id"] = reading_id

    db.lpush("readings", json.dumps(document))

    return reading_id

def get_readings(limit=50):
    db = get_db()

    raw_readings = db.lrange("readings", 0, limit - 1)

    readings = []

    for item in raw_readings:
        readings.append(json.loads(item))

    return readings
