import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# 1. Settings
num_rows = 1000  # 1000 cycles of data
start_time = datetime.now()
data_list = []

print("Generating Synthetic Data for 400kV Substation...")

for i in range(num_rows):
    current_time = start_time + timedelta(minutes=i)

    # 2. Creating Electrical Data (with small random noise)
    voltage = round(random.uniform(395.0, 405.0), 2)  # Normal 400kV range
    load_mw = round(random.uniform(200.0, 450.0), 2)  # Transformer load
    current_ka = round((load_mw * 1000) / (1.732 * voltage), 3)  # I = P / (1.732 * V)

    # 3. Creating Temperature Data (Physics-based: Load increase = Temp increase)
    base_temp = 40.0  # Ambient
    temp_rise = (load_mw / 500) * 45.0  # Simple thermal model
    oil_temp = round(base_temp + temp_rise + random.uniform(-1, 1), 2)

    # 4. Breaker Status (0 = Open, 1 = Closed)
    # 99% time closed-ah irukum, rare-ah trip aagura mathiri
    breaker_status = 1 if random.random() > 0.01 else 0

    data_list.append([current_time, voltage, current_ka, load_mw, oil_temp, breaker_status])

# 5. Save to CSV
df = pd.DataFrame(data_list,
                  columns=['Timestamp', 'Voltage_kV', 'Current_kA', 'Load_MW', 'Oil_Temp_C', 'Breaker_Status'])
df.to_csv('substation_data.csv', index=False)

print("Success! 'substation_data.csv' created with 1000 rows.")