import numpy as np

daily_prices = np.array([100, 105, 98, 110, 102])

mean_price = np.mean(daily_prices)
max_price = np.max(daily_prices)
lowest_day_index = np.argmin(daily_prices)
volatility = np.std(daily_prices)
first_quartile = np.percentile(daily_prices, 25)

print(mean_price)
print(max_price)
print(lowest_day_index)
print(round(volatility, 3))
print(first_quartile)