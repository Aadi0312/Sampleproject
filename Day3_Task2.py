import csv
import pandas as pd
data=[["id","name","department","salary","city"],
[1,"Arun","Sales",30000,"Chennai"],
[2,"Priya","HR",45000,"Chennai"],
[3,"Rahul","IT",60000,"Bangalore"],
[4,"Divya","IT",75000,"Chennai"],
[5,"Karthik","Finance",90000,"Mumbai"],
[6,"Meena","Sales",52000,"Bangalore"],
[7,"Suresh","IT",68000,"Chennai"],
[8,"Anitha","HR",48000,"Mumbai"]]
with open("Employees.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerows(data)
df=pd.read_csv("Employees.csv")
# 2. head(), info(), describe():
print(df.head())
print("\n ",df.tail())
print(df.info())
print(df.describe())
#df.head() previews the first 5 rows so you can quickly verify column names and sample values.
#df.info() displays the DataFrame's index range, column count, non-null counts, data types (int64, object), and memory usage.
#df.describe() computes summary statistics (count, mean, std, min, quartiles, max) for numeric columns.
# 3. Select name column, then name and salary together:
print("\n Name column : \n",df["name"])
print("\n Name and Salary together : \n", df[["name","salary"]])
# 4. loc and iloc:
#LOC: Select filter and modify rows/columns using their labels
print("People staying in chennai : \n",df.loc[df["city"]=="Chennai","name"].tolist())
print(" Slicing using iloc : \n ",df.iloc[0:3,1:3])
# 5. Filtering by salary > 50000 and IT department:
print("\n Salary>50000 : \n" ,df.loc[df["salary"]>50000,"name"].tolist())
print(" No of employees whose salary is greater than 50000 : ",len(df[df["salary"]>50000]))
print("\n IT Employees : \n",df.loc[df["department"]=="IT","name"].tolist())
print("No of IT employees :",len(df[df["department"]=="IT"]))
print(" IT employees having salary >50000 : \n")
print(df [(df["department"]=="IT") &  ( df["salary"]>50000)])
#Bonus :

# Example monthly order DataFrames (replace with pd.read_csv("orders_jan.csv"), etc.)
orders_m1 = pd.DataFrame({
    "order_id": ["1", "2", "3"],
    "customer_id": [101, 102, 101],
    "amount": [500.0, 600.0, 700.0]
})

orders_m2 = pd.DataFrame({
    "order_id": ["4", "5", "6"],
    "customer_id": [103, 104, 102],
    "amount": [300.0, 900.0, 400.0]
})

combined_orders = pd.concat([orders_m1, orders_m2], ignore_index=True)

combined_summary = combined_orders.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)
print(combined_summary)