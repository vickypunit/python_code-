""" WAP to generate graph of sin and cos"""
import matplotlib.pyplot as plt
import numpy as np
range_num=np.linspace( 1,10,100)
print(range_num)
sin_angle=np.sin(range_num)
cos_range=np.cos(range_num)
#createing graph
plt.plot(range_num,sin_angle,color="blue")
plt.plot(range_num,cos_range,color="pink")
plt.xlabel("Range")
plt.ylabel("Sine and Cosine Angles")
plt.legend("Sign","Cosine")
plt.grid(True)
#saving graph in computer
plt.savefig("sin_cos.png")
plt.show()




