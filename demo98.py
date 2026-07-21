# wap to demostrate the use of scatter point graph 
# scttter point graph  is a graph that dones data movement by using points as plt;
import matplotlib.pyplot as plt;
conding_conclave_versions=[1,2,3,4,5];
participated_students=[105,82,118,150,120];
plt.title("participated students in conding conclave");
plt.xlabel("Versions of coding conclave");
plt.ylabel("participants");
plt.scatter(conding_conclave_versions,participated_students,color="red");
plt.show();