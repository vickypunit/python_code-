""" WAP to demonstrate the use of matplotlib libraray."""
import matplotlib.pyplot as plt
import numpy as np
arr1=np.array([1, 3, 5, 7])
arr2=np.array([2, 4, 6, 8])
plt.plot(arr1,arr2)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Plot Tital')
plt.show()