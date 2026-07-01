from machine import Pin, ADC
import time

soil_1 = ADC(Pin(33))
soil_1.atten(ADC.ATTN_11DB)

soil_2 = ADC(Pin(25))
soil_2.atten(ADC.ATTN_11DB)

while True:
    soil_1_value = soil_1.read()
    soil_2_value = soil_2.read()

    print("Soil sensor 1:", soil_1_value)
    print("Soil sensor 2:", soil_2_value)
    print("----------------------")

    time.sleep(2)