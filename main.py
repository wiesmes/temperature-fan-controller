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

temperature = [10,20,30,40,50]
for temp in temperature:
    fanspeed = calculate_fan_speed(temp)

    print("Temperature:", temp)
    print("Fan Speed:", fanspeed)


while True:
    print(" Checking Temperature...")

    fanspeed = calculate_fan_speed(temp)

    print("Temperature:", temp)
    print("Fan Speed:", fanspeed)