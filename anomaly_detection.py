import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

# 1. Setup Input (Example: Sensor Readings)
data = np.array([[10], [12], [11], [13], [11], [10], [100], [12], [11], [-50]])
df = pd.DataFrame(data, columns=['Value'])

# 2. Initialize Model
# 'contamination' is your expected % of outliers
model = IsolationForest(contamination=0.2, random_state=42)
model.fit(df[['Value']])

# 3. Generate Output: The Anomaly Score
# decision_function gives the "anomaly score"
# predict gives the label (1 for normal, -1 for anomaly)
df['Anomaly_Score'] = model.decision_function(df[['Value']])
df['Is_Normal'] = model.predict(df[['Value']])

# 4. Interpret Results
# Higher Score = Normal
# Lower/Negative Score = "Idhu normal illa"
print(df.sort_values(by='Anomaly_Score'))