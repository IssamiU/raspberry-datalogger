import adafruit_dht
import board
import time

DHT_SENSOR = adafruit_dht.DHT11(board.D17)

def read_sensor():
    try:
        temperature = DHT_SENSOR.temperature
        humidity = DHT_SENSOR.humidity

        if temperature is None or humidity is None:
            return None

        return {
            "temperature": temperature,
            "humidity": humidity
        }

    except RuntimeError as error:
        print(f"Erro temporário DHT11: {error}")
        return None

    except Exception as error:
        print(f"Erro crítico DHT11: {error}")
        DHT_SENSOR.exit()
        return None


if __name__ == "__main__":
    while True:
        reading = read_sensor()

        if reading:
            print(
                f"Temperatura: {reading['temperature']}°C | "
                f"Umidade: {reading['humidity']}%"
            )

        time.sleep(3)
