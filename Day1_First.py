customers=[{"name":"Arun","units":80},{"name":"Priya","units":150},
           {"name":"Rahul","units":250},{"name":"Divya","units":320}]
def calculate_bill(units,rate=5):
    return units*rate
# Process all customers using default rate
for customer in customers:
    bill=calculate_bill(customer["units"])
    print(f"{customer["name"]}",f" {bill}")
# Override default rate for Divya
divya_override_bill=calculate_bill(320,rate=6)
print(f"Divya (rate 6 ) {divya_override_bill}")
#Task 2:
def total_marks(*args):
    return sum(args)
def show_profile(**kwargs):
    for key,values in kwargs.items():
        print(f"{key}:{values}")
show_profile(name="Arun",age=25,city="Chennai")
print(total_marks(80,70,90))
print(total_marks(55,65))
#Bonus challenge:
units=100
while units<=500:
    bill=units*5
    print(f"Units : {units}, Rate: {bill}")
    units+=100


