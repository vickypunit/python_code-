""" WAP to dgenerate plot for for yearwise sale of a shopkeer by using
matplotlib library"""
import matplotlib.pyplot as plt
import numpy as np
sale_years=np.array([2020,2021,2022,2023,2024,2025])
sale_amount=np.array([500,1200,150,700,200,220])
plt.plot(sale_years,sale_amount,color='hotpink',linewidth='4',linestyle='--',marker='o')
plt.xlabel('Years')
plt.ylabel('Sale Amount')
plt.title('Yearwise Sale of Shopkeeper')
plt.show()