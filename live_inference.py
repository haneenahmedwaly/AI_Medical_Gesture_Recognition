
from machine import ADC, Pin
import time

print("AI SIGN GLOVE - LIVE MODE")
print("READY")

NUM_SENSORS = 10

s0 = Pin(2, Pin.OUT)
s1 = Pin(3, Pin.OUT)
s2 = Pin(4, Pin.OUT)
s3 = Pin(5, Pin.OUT)

adc = ADC(26)

def read_channel(channel):
    s0.value(channel & 1)
    s1.value((channel >> 1) & 1)
    s2.value((channel >> 2) & 1)
    s3.value((channel >> 3) & 1)

    time.sleep_ms(2)
    return adc.read_u16()

def read_sensors():
    readings = []
    for channel in range(NUM_SENSORS):
        readings.append(read_channel(channel))
    return readings

while True:
    values = read_sensors()

    # Send exactly 10 sensor readings
    print("DATA," + ",".join(str(v) for v in values))

    time.sleep_ms(50)
