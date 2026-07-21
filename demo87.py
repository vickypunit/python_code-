import pandas as pd

# Creating the DataFrame
emp_df = pd.DataFrame({
    "empid": [39, 14, 26, 89, 52, 15],
    "empname": ["vicky", "khushi", "shubham", "sahil", "shivam", "ravi"],
    "dept": ["HR department", "finance", "HR department", "IT department", "HR department", "finance"],
    "salary": [50000, 60000, 70000, 80000, 90000, 55000]
})
print("Original DataFrame:")
print(emp_df)
pivot_table = pd.pivot_table(emp_df, index='dept', values='salary', aggfunc='mean')
print("Pivot Table (Average Salary by Department):")
print(pivot_table)