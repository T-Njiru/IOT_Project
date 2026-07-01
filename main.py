import network
import time
import dht
import json
from machine import Pin, ADC
from umqtt.simple import MQTTClient

# ==========================
# Wi-Fi details
# ==========================
WIFI_NAME = "TedN"
WIFI_PASSWORD = "smthsmart"

# ==========================
# MQTT details
# ==========================
MQTT_BROKER = "broker.hivemq.com"
MQTT_CLIENT_ID = "ttgo_lora32_vermiculture_001"
MQTT_TOPIC = b"strathmore/ics4111/group4e/vermiculture"

# ==========================
# Sensor pins
# ==========================
DHT_PIN = 25
SOIL_1_PIN = 34
SOIL_2_PIN = 35
MQ5_PIN = 32

# ==========================
# Sensor setup
# ==========================
dht_sensor = dht.DHT22(Pin(DHT_PIN))

soil_1 = ADC(Pin(SOIL_1_PIN))
soil_1.atten(ADC.ATTN_11DB)

soil_2 = ADC(Pin(SOIL_2_PIN))
soil_2.atten(ADC.ATTN_11DB)

mq5 = ADC(Pin(MQ5_PIN))
mq5.atten(ADC.ATTN_11DB)

# ==========================
# Connect Wi-Fi
# ==========================
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    print("Connecting to Wi-Fi...")
    wlan.connect(WIFI_NAME, WIFI_PASSWORD)

    timeout = 20

    while not wlan.isconnected() and timeout > 0:
        print(".", end="")
        time.sleep(1)
        timeout -= 1

    print()

    if wlan.isconnected():
        print("Wi-Fi connected")
        print("IP address:", wlan.ifconfig()[0])
        return wlan
    else:
        print("Wi-Fi connection failed")
        return None

# ==========================
# Connect MQTT
# ==========================
def connect_mqtt():
    try:
        client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER)
        client.connect()
        print("MQTT connected")
        return client
    except Exception as e:
        print("MQTT connection failed:", e)
        return None

# ==========================
# Soil status helper
# Adjust after testing your sensors
# ==========================
def get_soil_status(value):
    if value > 3000:
        return "Dry"
    elif value < 1500:
        return "Too Wet"
    else:
        return "Normal"

# ==========================
# Gas status helper
# ==========================
def get_gas_status(value):
    if value > 2500:
        return "High gas level"
    else:
        return "Normal"

# ==========================
# Start connections
# ==========================
wlan = connect_wifi()
mqtt_client = connect_mqtt()

# ==========================
# Main loop
# ==========================
while True:
    try:
        dht_sensor.measure()

        temperature = dht_sensor.temperature()
        humidity = dht_sensor.humidity()

        soil_1_value = soil_1.read()
        soil_2_value = soil_2.read()
        mq5_value = mq5.read()

        data = {
            "device_id": "TTGO_LORA32_001",
            "bed_id": "BED_001",
            "temperature_c": temperature,
            "humidity_percent": humidity,
            "soil_moisture_1_raw": soil_1_value,
            "soil_moisture_2_raw": soil_2_value,
            "soil_1_status": get_soil_status(soil_1_value),
            "soil_2_status": get_soil_status(soil_2_value),
            "mq5_gas_raw": mq5_value,
            "gas_status": get_gas_status(mq5_value),
            "timestamp": time.time()
        }

        # Convert data to JSON for MQTT publishing
        message = json.dumps(data)

        # Print readings neatly in Thonny
        print("Publishing data:")
        print("Device ID:", data["device_id"])
        print("Bed ID:", data["bed_id"])
        print("Temperature:", data["temperature_c"], "°C")
        print("Humidity:", data["humidity_percent"], "%")
        print("Soil Moisture 1:", data["soil_moisture_1_raw"])
        print("Soil Moisture 1 Status:", data["soil_1_status"])
        print("Soil Moisture 2:", data["soil_moisture_2_raw"])
        print("Soil Moisture 2 Status:", data["soil_2_status"])
        print("MQ-5 Gas:", data["mq5_gas_raw"])
        print("Gas Status:", data["gas_status"])
        print("Timestamp:", data["timestamp"])

        # Publish to MQTT
        if mqtt_client is not None:
            mqtt_client.publish(MQTT_TOPIC, message)
            print("Published to MQTT")
        else:
            print("MQTT not connected. Trying again...")
            mqtt_client = connect_mqtt()

        print("-------------------------")

    except Exception as e:
        print("Error:", e)

    time.sleep(10)