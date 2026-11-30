from machine import ADC, Pin
import time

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

    time.sleep_ms(10)
    return adc.read_u16()

while True:
    for channel in range(10):
        value = read_channel(channel)
        print("Sensor", channel + 1, ":", value)

    print("----------------------")
    time.sleep(2.0)