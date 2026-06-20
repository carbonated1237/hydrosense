import numpy as np

def soil_moisture_simulation(initial_moisture, rainfall, evap_rate, steps):
    moisture = [initial_moisture]

    for t in range(steps):
        new_value = moisture[-1] + rainfall[t] - evap_rate[t]

        # prevent unrealistic values
        new_value = max(0, min(100, new_value))

        moisture.append(new_value)

    return moisture


def irrigation_response(moisture, threshold=30, irrigation_amount=10):
    return [m + irrigation_amount if m < threshold else m for m in moisture]