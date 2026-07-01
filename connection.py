import network
import time

WIFI_NAME = "YOUR_WIFI_NAME"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"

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
    print("Connected successfully")
    print("IP address:", wlan.ifconfig()[0])
else:
    print("Failed to connect")