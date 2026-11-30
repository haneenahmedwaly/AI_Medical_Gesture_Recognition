import network
import time

wlan = network.WLAN(network.STA_IF)

wlan.active(False)
time.sleep(1)
wlan.active(True)

print("Scanning Wi-Fi networks...")

networks = wlan.scan()

for item in networks:
    name = item[0].decode("utf-8", "replace")
    print("Network:", repr(name), "| Signal:", item[3])

print("Networks found:", len(networks))