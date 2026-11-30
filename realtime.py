from machine import Pin, ADC
import time

# CD4067 select pins
S0 = Pin(2, Pin.OUT)
S1 = Pin(3, Pin.OUT)
S2 = Pin(4, Pin.OUT)
S3 = Pin(5, Pin.OUT)

# Analog input
adc = ADC(26)

MUX_DELAY_MS = 2

def read_sensor(channel):
    S0.value(channel & 1)
    S1.value((channel >> 1) & 1)
    S2.value((channel >> 2) & 1)
    S3.value((channel >> 3) & 1)

    time.sleep_ms(MUX_DELAY_MS)
    return adc.read_u16()

print("READY")

while True:
    values = []

    for channel in range(10):
        values.append(read_sensor(channel))

    print(",".join(str(v) for v in values))
    time.sleep_ms(50)