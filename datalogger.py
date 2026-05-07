import time
from sensor import read_sensor
from database import save_reading

INTERVAL_SECONDS = 5

if __name__ == "__main__":
    print("Datalogger iniciado...")

    while True:
        try:
            reading = read_sensor()

            if reading is None:
                print("Falha ao ler sensor DHT11")
            else:
                inserted_id = save_reading(reading)

                print(
                    f"Leitura salva | ID: {inserted_id} | "
                    f"Temp: {reading['temperature']}°C | "
                    f"Umidade: {reading['humidity']}%"
                )

        except Exception as error:
            print(f"Erro no datalogger: {error}")

        time.sleep(INTERVAL_SECONDS)
