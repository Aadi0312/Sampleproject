import csv
import pandas as pd
data=[["customer_id","name","city"],[101,"Arun","Chennai"],[102,"Priya","Mumbai"],[103,"Rahul","Chennai"],
      [105,"Divya","Bangalore"]]
with open("customers.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerows(data)
# Load customers dataset:
cust=pd.read_csv("customers.csv")
cust=cust.drop_duplicates()
print(cust)
# Load cleaned orders dataset:
orders=pd.read_csv("orders.csv")
orders=orders.drop_duplicates()
print(orders)
median_value=orders['amount'].median()
orders['amount']=orders['amount'].fillna(median_value)
orders['order_id']=orders['order_id'].astype(str)
# INNER JOIN:
inner_join=pd.merge(cust,orders,on="customer_id",how="inner")
print("\n Inner Join :")
print(inner_join)
print("Inner join rows: ",len(inner_join))
# LEFT JOIN:
left_join=pd.merge(cust,orders,on="customer_id",how="left") 
print("LEFT JOIN :")
print(left_join)
# Find customers without orders:
no_orders=left_join[left_join["order_id"].isna()]
print("\n Customers with no orders: ")
print(no_orders)
print(no_orders[["customer_id","name"]])
# OUTER JOIN:
outer_join=pd.merge(cust,orders,on="customer_id",how="outer",indicator=True)
print(" \n Outer JOIN :",outer_join)
# Find orders without customer records:
unmatched_orders=outer_join[outer_join["name"].isna()]
print("\nOrders without customer records:")
print(unmatched_orders)
print(unmatched_orders[["customer_id","order_id"]])
#Join	Explanation	 Usage
#InnerJoin	Returns only matching records from both datasets. When we need customers who have placed orders.
#LeftJoin	Returns all records from the left dataset and matching records from the right dataset.	When we need all customers, including those without orders.
#OuterJoin	Returns all records from both datasets, matching wherever possible.	When we need to identify unmatched records from either dataset.

