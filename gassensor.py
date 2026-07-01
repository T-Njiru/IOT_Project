from machine import Pin, ADC
import time

mq5 = ADC(Pin(32))
mq5.atten(ADC.ATTN_11DB)

while True:
    mq5_value = mq5.read()

    print("MQ-5 gas value:", mq5_value)
    print("----------------------")

    time.sleep(2)