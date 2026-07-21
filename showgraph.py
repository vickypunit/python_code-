import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
kn_df=pd.read_excel("CB_knowledgeBase.xlsx")
df=(kn_df.groupby(['Category'])['Frequency'].sum().sort_values(ascending=False))
print(df)
plt.figure(figsize=(6,4),facecolor='pink')
df.plot(kind='pie',ylabel="")
plt.savefig("frequency_pie.png")
