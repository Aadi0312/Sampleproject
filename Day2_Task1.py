import csv
import json
#Names.txt:
names=["Arun","Priya","Rahul","Divya","Karthik"]
with open("names.txt","w") as file:
    for name in names:
        file.write(name +" \n")
# 2. Read names with line numbers
print("Names:")
with open("names.txt","r") as file:
    for i,name in enumerate(file,start=1):
        print(f"{i}.{name.strip()}")
# 3. Create students.csv
students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 60},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 88},
    {"name": "Karthik", "marks": 45}
]
with open("students.csv","w",newline="") as file:
    writer=csv.DictWriter(file,fieldnames=["name","marks"])
    writer.writeheader()
    writer.writerows(students)
# 4. Read CSV and print marks above 60
print("\n students scoring marks above 60:")
with open("students.csv","r") as file:
    reader=csv.DictReader(file)
    for stud in reader:
        if(int(stud["marks"]))>60:
                print(f"{stud["name"]} {stud["marks"]}")
#5. Save students into JSON
with open("students.json","w") as file:
     json.dump(students,file,indent=2)
     # 6. Read JSON
with open("students.json","r") as file:
     data=json.load(file)
     print("\nStudents JSON:")
     print(data)
# 7. Handle missing file
try:
     with open("missing.txt","r") as file:
          print(file.read())
except FileNotFoundError:
     print("missing.txt -> File not found")