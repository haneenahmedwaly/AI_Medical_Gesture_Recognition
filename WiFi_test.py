import network
import socket
import time

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

LAPTOP_IP = "10.152.130.86"
PORT = 5000

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

if not wlan.isconnected():
    print("Connecting to Wi-Fi...")
    wlan.connect("Oppo A38", "marioma304")

    start = time.ticks_ms()

    while not wlan.isconnected():
        if time.ticks_diff(time.ticks_ms(), start) > 30000:
            raise RuntimeError(
                "Wi-Fi timeout. Status: {}".format(wlan.status())
            )

        time.sleep_ms(500)

print("Wi-Fi connected!")
print("Pico IP:", wlan.ifconfig()[0])

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(10)

try:
    print("Connecting to laptop...")
    client.connect((LAPTOP_IP, PORT))
    print("Connected to laptop!")

    for number in range(1, 6):
        message = "Hello from Pico - message {}\n".format(number)
        client.write(message.encode("utf-8"))
        print("Sent:", number)
        time.sleep(1)

except OSError as error:
    print("TCP connection/send error:", error)

finally:
    client.close()
    print("Test finished.")