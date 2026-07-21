# wap to demostrate use of bar chart
import matplotlib.pyplot as plt;
counting_years_list=[2005,2010,2015,2020,2025];
population_list=[800,1250,1890,2200,3100];
plt.title("Population Growth Chart of village-rampur");
plt.xlabel("Years of counting");
plt.ylabel("population");
# pit.plot(counting_yeras_list.populatin_list);
plt.bar(counting_years_list,population_list,color="orange");
plt.show();