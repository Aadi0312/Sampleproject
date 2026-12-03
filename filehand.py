file=open("student.txt","w")
file.write("Welcome to python training")
file.close()
file=open("student.txt","r")
data=file.read()
print(data)
file.close()
with open("student.txt", "a",encoding="UTF-8") as file:
    file.write("\n Appended text:Python file handling")
    line=["\n I m Aaditya", "\n I graduated at SJCE","\n I m 25yrs old"]
with open("student.txt","a",encoding="UTF-8") as file:
    file.writelines(line)
import csv
with open("Employee.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Name","Age","Course"])
    writer.writerow(["Vishal",26,"DS"])
    writer.writerow(["Nataraj",25,"Developer"])
import var
print(var.addition(10,50))
print(var.subtraction(80,67))