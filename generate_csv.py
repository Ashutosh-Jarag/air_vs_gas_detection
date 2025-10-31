import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

# Create base readings
temperature = np.random.uniform(20, 40, n).round(1)
humidity = np.random.uniform(30, 80, n).round(1)

# Initialize gas readings
mq2_smoke = np.random.uniform(50, 800, n)
mq135_co2 = np.random.uniform(350, 2000, n)
mq4_ch4 = np.random.uniform(0, 1000, n)
mq6_lpg = np.random.uniform(0, 1200, n)

# Randomly assign gas type labels
labels = np.random.choice(['Clean Air', 'Smoke', 'CO2', 'CH4', 'LPG'], size=n, p=[0.25, 0.2, 0.2, 0.2, 0.15])

# Adjust readings based on label (to make it realistic)
for i in range(n):
    if labels[i] == 'Smoke':
        mq2_smoke[i] = np.random.uniform(600, 800)
    elif labels[i] == 'CO2':
        mq135_co2[i] = np.random.uniform(1500, 2000)
    elif labels[i] == 'CH4':
        mq4_ch4[i] = np.random.uniform(700, 1000)
    elif labels[i] == 'LPG':
        mq6_lpg[i] = np.random.uniform(900, 1200)
    elif labels[i] == 'Clean Air':
        mq2_smoke[i] = np.random.uniform(50, 150)
        mq135_co2[i] = np.random.uniform(350, 450)
        mq4_ch4[i] = np.random.uniform(0, 50)
        mq6_lpg[i] = np.random.uniform(0, 60)

# Create DataFrame
data = pd.DataFrame({
    'Temperature (°C)': temperature,
    'Humidity (%)': humidity,
    'MQ2_Smoke (ppm)': mq2_smoke.round(2),
    'MQ135_CO2 (ppm)': mq135_co2.round(2),
    'MQ4_CH4 (ppm)': mq4_ch4.round(2),
    'MQ6_LPG (ppm)': mq6_lpg.round(2),
    'Gas_Type': labels
})

# Save to CSV
data.to_csv("gas_detection_data.csv", index=False)
print("✅ File 'gas_detection_data.csv' created successfully!")
#print(data.head(10))


# Sample Data
"""
| Temperature (°C) | Humidity (%) | MQ2_Smoke (ppm) | MQ135_CO2 (ppm) | MQ4_CH4 (ppm) | MQ6_LPG (ppm) | Gas_Type  |
| ---------------- | ------------ | --------------- | --------------- | ------------- | ------------- | --------- |
| 22.5             | 68.4         | 120.4           | 380.5           | 25.3          | 30.2          | Clean Air |
| 33.8             | 48.6         | 740.2           | 900.4           | 350.2         | 500.3         | Smoke     |
| 29.1             | 60.2         | 200.4           | 1800.6          | 150.8         | 200.5         | CO2       |
| 36.4             | 70.1         | 300.9           | 500.1           | 950.2         | 400.4         | CH4       |
| 27.5             | 55.5         | 150.3           | 400.0           | 60.1          | 1100.9        | LPG       |

"""