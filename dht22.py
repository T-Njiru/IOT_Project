from machine import Pin
import dht
import time

dht_sensor = dht.DHT22(Pin(32))

while True:
    try:
        dht_sensor.measure()

        temperature = dht_sensor.temperature()
        humidity = dht_sensor.humidity()

        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")
        print("----------------------")

    except Exception as e:
        print("DHT22 error:", e)

    time.sleep(3)