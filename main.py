import math



print("Temperature Fan Controller")

def calculate_fan_speed(temp):
    if temp < 25:
        return 0
    elif temp < 35:
        return 30
    elif temp < 45:
        return 60
    else:
        return 100
'''
temperature = [10,20,30,40,50]
for temp in temperature:
    fanspeed = calculate_fan_speed(temp)

    print("Temperature:", temp)
    print("Fan Speed:", fanspeed)
'''

'''
while True:
    print(" Checking Temperature...")

    fanspeed = calculate_fan_speed(temp)

    print("Temperature:", temp)
    print("Fan Speed:", fanspeed)
'''

def calculate_voltage(ADC_value):
    voltage = (ADC_value / 4095.0) * 3.3
    return voltage


def calculate_resistance(voltage):
    resistance = (10000 * voltage)/(3.3 -voltage)
    return resistance


def calculate_temperature(resistance):
    R0 = 10000
    T0 = 298.15
    B = 3950

    temperature_kelvin = 1 / ((1 / T0) + (1 / B) * math.log(resistance / R0))
    temperature_celsius = temperature_kelvin - 273.15

    return temperature_celsius



adc_value = 2500

voltage = calculate_voltage(adc_value)
resistance = calculate_resistance(voltage)
temperature = calculate_temperature(resistance)
fanspeed = calculate_fan_speed(temperature)

print("ADC:", adc_value)
print("Voltage:", voltage)
print("Resistance:", resistance)
print("Temperature:", temperature)
print("Fan Speed:", fanspeed)