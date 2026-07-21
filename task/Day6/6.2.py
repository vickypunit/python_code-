import numpy as np

city_A_temps = np.array([15, 18, 20, 17, 19])
city_B_temps = np.array([16, 21, 18, 22, 20])

combined = np.stack((city_A_temps, city_B_temps), axis=1)
temp_diff = np.abs(city_A_temps - city_B_temps)
avg_diff = np.mean(temp_diff)
reshaped_diff = temp_diff.reshape(1, -1)
greater_than_5 = np.any(temp_diff > 5)

print(combined)
print(avg_diff)
print(reshaped_diff)
print(greater_than_5)