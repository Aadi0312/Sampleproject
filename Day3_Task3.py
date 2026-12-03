import csv
import pandas as pd
# 1. Create orders.csv and load it
data=[["order_id","customer_id","amount"],[1,101,500],[2,102,],[3,101,700],[3,101,700],[4,103,300],[5,104,900]]
with open("orders.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerows(data)
df=pd.read_csv("orders.csv")
#2: Missing values and duplicates :
print("Missing values :")
print(df.isna().sum())
#3: Find duplicate rows
print("\n Duplicate Rows :")
print(df.duplicated().sum())
#4: Remove Duplicate rows:
df=df.drop_duplicates()
#5: Calculate median before filling missing values
median_value=df["amount"].median()
print(" \n Median Used : ",median_value)
#6 :Fill missing amount with median
df["amount"]=df["amount"].fillna(median_value)
# Convert data types:
df["amount"]=df["amount"].astype(float)
df["order_id"]=df["order_id"].astype(str)
print("Amount - : ",df["amount"].dtype)
print("ORDER_ID : ", df["order_id"].dtype)
# Group by customer_id and aggregate:
res=df.groupby("customer_id").agg(total=("amount","sum"),orders=("order_id","count"))
print("\n Customer_id wise aggregation :")
print(res)
