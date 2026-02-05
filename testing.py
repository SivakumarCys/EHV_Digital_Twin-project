import numpy as np
import pandas as pd
from datetime import datetime, timedelta


def run_validation_test(condition="normal"):
    # Baseline setup
    time_steps = 100
    base_temp = 45.0  # Celsius
    twin_baseline = np.full(time_steps, base_temp)

    # 1. Add Sensor Noise (Gaussian White Noise)
    noise = np.random.normal(0, 0.5, time_steps)
    real_sensor = twin_baseline + noise

    # 2. Inject Fault Conditions
    warning_triggered_at = None
    failure_actual_at = 80  # We force a "failure" at step 80

    if condition == "overload":
        # Gradual linear increase in temperature
        real_sensor[40:] += np.linspace(0, 20, 60)
    elif condition == "cooling_failure":
        # Sudden exponential spike
        real_sensor[50:] += np.exp(np.linspace(0, 3.5, 50))

        # 3. Check Prediction Accuracy & Early Warning
    # Threshold for "Early Warning" is 52°C
    threshold = 52.0
    for i, val in enumerate(real_sensor):
        if val > threshold and warning_triggered_at is None:
            warning_triggered_at = i

    # KPI Calculations
    early_warning_time = failure_actual_at - warning_triggered_at if warning_triggered_at else 0
    # Accuracy: 1 - (Mean Absolute Error / Baseline)
    mae = np.mean(np.abs(real_sensor[:40] - twin_baseline[:40]))
    accuracy = max(0, 100 - (mae * 2))

    return {
        "Condition": condition,
        "Accuracy (%)": round(accuracy, 2),
        "Early Warning (steps)": early_warning_time,
        "Status": "PASS" if early_warning_time > 10 else "FAIL (Too Late)"
    }


# Run the tests
results = [run_validation_test(c) for c in ["overload", "cooling_failure"]]
print(pd.DataFrame(results))