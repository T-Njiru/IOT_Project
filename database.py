import json
import sqlite3
from datetime import datetime
import paho.mqtt.client as mqtt

# ==========================
# MQTT details
# ==========================
MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_TOPIC = "strathmore/ics4111/group4e/vermiculture"

# ==========================
# Database setup
# ==========================
DB_NAME = "vermiculture_readings.db"

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT,
            bed_id TEXT,
            temperature_c REAL,
            humidity_percent REAL,
            soil_moisture_1_raw INTEGER,
            soil_moisture_2_raw INTEGER,
            soil_1_status TEXT,
            soil_2_status TEXT,
            mq5_gas_raw INTEGER,
            gas_status TEXT,
            timestamp_from_device REAL,
            received_at TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_to_database(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sensor_readings (
            device_id,
            bed_id,
            temperature_c,
            humidity_percent,
            soil_moisture_1_raw,
            soil_moisture_2_raw,
            soil_1_status,
            soil_2_status,
            mq5_gas_raw,
            gas_status,
            timestamp_from_device,
            received_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("device_id"),
        data.get("bed_id"),
        data.get("temperature_c"),
        data.get("humidity_percent"),
        data.get("soil_moisture_1_raw"),
        data.get("soil_moisture_2_raw"),
        data.get("soil_1_status"),
        data.get("soil_2_status"),
        data.get("mq5_gas_raw"),
        data.get("gas_status"),
        data.get("timestamp"),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT broker")
        client.subscribe(MQTT_TOPIC)
        print("Subscribed to topic:", MQTT_TOPIC)
    else:
        print("Failed to connect. Return code:", rc)

def on_message(client, userdata, message):
    try:
        payload = message.payload.decode()
        print("\nMessage received:")
        print(payload)

        data = json.loads(payload)

        save_to_database(data)

        print("Saved to database successfully")

    except Exception as e:
        print("Error processing message:", e)

# ==========================
# Main program
# ==========================
create_database()

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("Connecting to MQTT broker...")
client.connect(MQTT_BROKER, MQTT_PORT, 60)

client.loop_forever()