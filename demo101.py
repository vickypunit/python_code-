# Wap to stotre records of any 10 friends in a data frame.
# also add a colunm 'dob' on the basic of dob perform resampling
# A...=find month that contains birthday of max number of friends.
# b...=find month that contains birthday of min number of friends.
#c...=find month that has no any brithday.
# d...=find the average count 
import pandas as pd;
friends_dict={"fname":["shambhavi","priyanshu","divyanshu","riya","nidhu","abni","shamridhi","divya"],
            "dob":["09-07-2007","28-01-2000","21-01-2002","16-08-2006","03-03-2005","04-05-2008","31-12-2018","02-09-2018"]};
friends_df=pd.DataFrame(friends_dict);
friends_df["dob"]=pd.to_datetime(friends_df["dob"],format="%d-%m-%Y");
#sorted_df=friend_df.sort_values("Dob");
count=0;
max=1;
month="";
for x in friends_df["dob"]:
    count=0;
    for y in friends_df["dob"]:
        if (x.to_pydatetime().month==y.to_pydatetime().month and x.to_pydatetime().year==y.to_pydatetime().year):
            count=count+1;
    if(count>max):
        max=count;
        month=(str(x.to_pydatetime().month)+"-"+str(x.to_pydatetime().year));
print("month number is:",month, "it has birthday of",max,"person.");
print("Min");
# finding minimum month of minimum birthdays(overall data)
# getting name of all months
friends_df["month"]=friends_df["dob"].dt.month_name();
# getting month count
month_count=friends_df["month"].value_counts();
print("name of maonth that has minimum birthdays: ",month_count.idxmin());
print("Number of birthdy in this month : ",month_count.min());
# find month that has birthday of 0 person
month_list=["January","Febuary","March","April","May","June","July","August","September","October","November","December"];
#for brith_month in friends_df["month"]:
dob_month_list=list(friends_df["month"]);
difference=[item for item in month_list if item not in dob_month_list];
print( "names of month that has birthday of 0 person:",difference);
print("Average birthday per month",month_count.sum()/12);