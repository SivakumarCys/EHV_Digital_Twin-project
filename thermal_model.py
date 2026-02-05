import numpy as np


def transformer_physics_model(load_pu, ambient_temp):
    # Constants for a typical Power Transformer (IEEE C57.91)
    delta_theta_to_r = 50.0  # Rated top-oil rise
    delta_theta_h_r = 30.0  # Rated hotspot rise
    R = 8.0  # Loss ratio
    n = 0.8  # Exponential constant
    m = 0.8  # Exponential constant

    # 1. Calculate Hotspot Temperature (Output 1)
    # Simplified steady-state calculation
    top_oil_rise = delta_theta_to_r * ((load_pu ** 2 * R + 1) / (R + 1)) ** n
    hotspot_rise = delta_theta_h_r * (load_pu ** (2 * m))

    hotspot_temp = ambient_temp + top_oil_rise + hotspot_rise

    # 2. Calculate Aging Acceleration Factor (FAA)
    # 110C is the reference temp for 1.0 aging
    faa = np.exp((15000 / 383.15) - (15000 / (hotspot_temp + 273.15)))

    # 3. Percent Loss of Life (Output 2)
    # Assuming this load stays for 1 hour; Base life is ~180,000 hours
    loss_of_life_hours = faa * 1
    percent_loss = (loss_of_life_hours / 180000) * 100

    return hotspot_temp, percent_loss


# Example Test
load = 1.2  # 120% overloaded
amb = 30  # 30 degrees Celsius
hst, lol = transformer_physics_model(load, amb)

print(f"Inputs: Load={load * 100}%, Ambient={amb}°C")
print(f"Output 1 (Hotspot): {hst:.2f}°C")
print(f"Output 2 (Loss of Life): {lol:.6f}% per hour")