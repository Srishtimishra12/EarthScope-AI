import matplotlib
# Force Matplotlib to use a stable Windows backend or non-interactive backend if you just want to save files
# matplotlib.use('TkAgg') 

import matplotlib.pyplot as plt
import numpy as np

# 1. Your data
years = np.array([2020, 2021, 2022, 2023, 2024, 2025])
temperature = np.array([25.1, 25.4, 25.8, 26.0, 26.5, 26.9])

for y, t in zip(years, temperature):
    print(f"{y}  {t}")

# 2. Calculate Trend Line (Linear Regression)
slope, intercept = np.polyfit(years, temperature, 1)
print(f"Temperature slope: {slope:.15f}")

if slope > 0:
    print("Temperature is increasing")
elif slope < 0:
    print("Temperature is decreasing")
else:
    print("Temperature is stable")

# 3. Plotting
plt.figure(figsize=(8, 5))
plt.scatter(years, temperature, color='red', label='Actual Data')
plt.plot(years, slope * years + intercept, color='blue', linestyle='--', label=f'Trend Line (Slope: {slope:.3f})')

plt.title('Temperature Trend Analysis - Apex Horizon')
plt.xlabel('Year')
plt.ylabel('Temperature (°C)')
plt.legend()
plt.grid(True)

# FIX: Save the plot as an image instead of hanging the terminal with plt.show()
output_image = 'temperature_trend.png'
plt.savefig(output_image, dpi=300)
print(f"Success! Trend plot saved cleanly to {output_image}")

# Optional: If you still want to show it, use plt.show() after saving, 
# but make sure to run the script using 'winpty python trend_detective.py'
# plt.show()