# Temperature-controlled fan, Raspberry Pi Pico (MicroPython)
# Thermistor in a voltage divider -> ADC -> temperature -> PWM -> MOSFET -> fan

from machine import ADC, Pin, PWM
import math
import time

# ---------- Hardware setup ----------
THERM_PIN = 26        # GP26 = ADC0.
FAN_PIN = 15          # GPIO driving the MOSFET gate. 

R_FIXED = 10000       # fixed resistor in the divider (ohms)
R0 = 10000            # thermistor resistance at 25 C (ohms)
T0 = 298.15           # 25 C in kelvin
B = 3950              # thermistor Beta constant (from its datasheet)
VREF = 3.3            # ADC reference voltage

SETPOINT = 30.0       # target temperature (C)
KP = 20.0             # fan % per degree above setpoint
MIN_DUTY = 25         # most fans stall below ~25% duty

adc = ADC(THERM_PIN)
fan = PWM(Pin(FAN_PIN))
fan.freq(25000)       # 25 kHz: above human hearing, so no PWM whine


# ---------- Step 1 + 2: sense and convert ----------
def read_temp(samples=16):
    # Average several readings to smooth out ADC noise
    total = 0
    for _ in range(samples):
        total += adc.read_u16()      # Pico returns 0..65535
    raw = total / samples

    v = raw / 65535 * VREF
    if v <= 0 or v >= VREF:
        return None                  # open or shorted sensor

    # Thermistor on the bottom of the divider (between ADC pin and GND):
    # V = VREF * Rt / (R_FIXED + Rt)  ->  Rt = R_FIXED * V / (VREF - V)
    r = R_FIXED * v / (VREF - v)

    # Beta equation: 1/T = 1/T0 + (1/B) * ln(R/R0)
    t_kelvin = 1 / (1 / T0 + math.log(r / R0) / B)
    return t_kelvin - 273.15


# ---------- Step 3: decide ----------
def fan_duty(temp):
    error = temp - SETPOINT
    if error <= 0:
        return 0                     # at or below setpoint: fan off
    duty = KP * error                # proportional control
    return max(MIN_DUTY, min(100, duty))


# ---------- Step 4: drive ----------
def set_fan(percent):
    fan.duty_u16(int(percent / 100 * 65535))


# ---------- Step 5: loop ----------
while True:
    t = read_temp()
    if t is None:
        set_fan(100)                 # fail safe: sensor fault -> full cooling
        print("Sensor fault")
    else:
        duty = fan_duty(t)
        set_fan(duty)
        print("Temp: {:.2f} C  Fan: {:.0f}%".format(t, duty))
    time.sleep(0.5)
