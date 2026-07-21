""" pivote example"""
import pandas as pd
data = {
    'Date': ['2023-01-01', '2023-01-01', '2023-01-02', '2023-01-02'],
    'City': ['Delhi', 'Mumbai', 'Delhi', 'Mumbai'],
    'Temperature': [32, 30, 33, 31]
}
df = pd.DataFrame(data)
pivot_df = df.pivot(index='Date', columns='City', values='Temperature')
print(pivot_df)