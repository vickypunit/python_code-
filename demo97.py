# wap to demostrate the legend and graph
import matplotlib.pyplot as plt;
counting_years_list=[2005,2010,2015,2020,2025];
male_population_list=[500,880,1400,1900,2500];
female_population_list=[300,500,1000,1880,2000];
plt.title("Genderwise population chart of village-rampur");
plt.xlabel("counting years");
plt.ylabel("population");
plt.plot(counting_years_list,male_population_list,color="navy",label="male");
plt.plot(counting_years_list,female_population_list,color="pink",label="female");
plt.legend(["polulations of male","populations of female"]);
plt.grid();
plt.show();