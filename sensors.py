from machine import Pin, ADC
import dht
import time

# DHT22 on GPIO25
dht_sensor = dht.DHT22(Pin(25))

# Capacitive soil moisture sensors
soil_1 = ADC(Pin(34))
soil_1.atten(ADC.ATTN_11DB)

soil_2 = ADC(Pin(35))
soil_2.atten(ADC.ATTN_11DB)

# MQ-5 gas sensor
mq5 = ADC(Pin(32))
mq5.atten(ADC.ATTN_11DB)

while True:
    try:
        dht_sensor.measure()

        temperature = dht_sensor.temperature()
        humidity = dht_sensor.humidity()

        soil_1_value = soil_1.read()
        soil_2_value = soil_2.read()
        mq5_value = mq5.read()

        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")
        print("Soil moisture 1:", soil_1_value)
        print("Soil moisture 2:", soil_2_value)
        print("MQ-5 gas:", mq5_value)
        print("--------------------------")

    except Exception as e:
        print("Sensor error:", e)

    time.sleep(5)