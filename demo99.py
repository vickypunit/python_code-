# wap to demostrate the use of subploting
# a subplot is used to draw morethen one graphs in a single output screen.
# for this purpose we have to use subplot() function.
#syntax:
#figure_obj.axis_obj=plt.subplots(number_of_rows,number_of_columns)
# ex: fig,ax=plt.subplots(1,2);
import matplotlib.pyplot as plt;
training_years=[2020,2021,2022,2023,2024,];
students=[95,115,83,117,125];
conding_conclave_versions=[1,2,3,4,5];
participated_students=[105,82,118,150,120];
fig,ax=plt.subplots(1,2);
fig.set_facecolor('pink');
ax[0].plot(training_years,students,color="navy");
ax[0].set_title("Yearwise students in training");
ax[0].set_xlabel("Year");
ax[0].set_ylabel("students");
ax[1].plot(conding_conclave_versions,participated_students,color="red")
ax[1].set_title("coding conclave participants");
ax[1].set_xlabel("coding conclave version");
ax[1].set_ylabel("participants");
plt.show();