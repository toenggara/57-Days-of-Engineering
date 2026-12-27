import math


def analyze_resistor(actual_power, rated_power):
    utilization = (actual_power / rated_power) * 100

    if utilization < 50:
        status = "NORMAL"
    elif utilization < 80:
        status = "CAUTION"
    elif utilization < 100:
        status = "WARNING"
    else:
        status = "OVERLOAD"
    return utilization, status


def get_valid_input(prompt, allow_zero):
    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value):
                print("ERROR: Please enter a finite number.")
                continue
            elif value < 0:
                print("ERROR: Negative number is not allowed.")
                continue
            elif value == 0 and not allow_zero:
                print("ERROR: Value must be greater than zero.")
                continue
            else:
                return value
        except ValueError:
            print("ERROR: Please enter a valid number")


def ask_repeat():
    while True:
        choice = input("Calculate Again? (Y/N): ").strip().upper()
        if choice == 'Y':
            return True
        elif choice == 'N':
            return False
        else:
            print("ERROR: Please enter 'Y' or 'N'.")


print("Voltage Divider Engineering Calculator\nDeveloped by Azhar Ramadhan\nDay 01 of 57 Days of Engineering")
print("=" * 50)

while True:
    vin = get_valid_input("Enter Input Voltage (V)  : ", True)
    r1 = get_valid_input("Enter Resistance R1 (Ohm) : ", False)
    r2 = get_valid_input("Enter Resistance R2 (Ohm) : ", False)
    rated_power_r1 = get_valid_input("Enter Power Rating R1 (W) : ", False)
    rated_power_r2 = get_valid_input("Enter Power Rating R2 (W) : ", False)

    r_total = r1 + r2
    i_total = vin / r_total
    v_r1 = i_total * r1
    v_r2 = i_total * r2
    v_out = (r2 / (r_total) * vin)
    p_r1 = i_total * v_r1
    p_r2 = i_total * v_r2
    total_power = p_r1 + p_r2
    util_r1, status_r1 = analyze_resistor(p_r1, rated_power_r1)
    util_r2, status_r2 = analyze_resistor(p_r2, rated_power_r2)

    print("INPUT PARAMETERS")
    print("Input Voltage    :", vin, "V")
    print("Resistance R1    :", r1, "Ohm")
    print("Resistance R2    :", r2, "Ohm")
    print("Power Rating R1  :", rated_power_r1, "W")
    print("Power Rating R2  :", rated_power_r2, "W")

    print("\nCIRCUIT ANALYSIS")
    print("Total Resistance :", r_total, "Ohm")
    print("Circuit Current  :", i_total, "A")
    print("Voltage R1       :", v_r1, "V")
    print("Voltage R2       :", v_r2, "V")
    print("Output Voltage   :", v_out, "V")

    print("\nPOWER ANALYSIS")
    print("Power R1     :", p_r1, "W")
    print("Power R2     :", p_r2, "W")
    print("Total Power  :", total_power, "W")

    print("\nRESISTOR HEALTH ASSESSMENT")
    print("R1 Utilization   :", util_r1, "%")
    print("R1 Status        :", status_r1)
    print("R2 Utilization   :", util_r2, "%")
    print("R2 Status        :", status_r2)

    print("=" * 50)

    if not ask_repeat():
        break
