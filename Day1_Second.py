class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def get_details(self):
       return f"{self.name} - {self.salary}"
    @property
    def annual_salary(self):
        return self.salary * 12
# Create employee objects:
emp1=Employee("Arun",30000)
emp2=Employee("Priya",45000)
print(emp1.get_details()) 
print(f"{emp1.name} annual salary : {emp1.salary}")
print(emp2.get_details())       
print(f"{emp2.name} annual salary : {emp2.salary} ")
#Task 2:
#wrapper is a function (or class) that surrounds another piece of code to extend or modify its behavior without changing the original code.
from functools import wraps
def log_call(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"calling {func.__name__}")
        return func(*args,**kwargs)
    return wrapper
class Employee1:
    def __init__(self,name,salary):
        self.name=name
        self._salary=salary
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self,value):
        if value<0:
            print("Invalid Salary")
        else:
            self._salary=value
    def get_details(self):
        return f"{self.name} {self.salary}"
    @property
    def annual_salary(self):
        return self.salary * 12
class Manager(Employee1):
        def __init__(self,name,salary,team_size):
            super().__init__(name,salary)
            self.team_size=team_size
        @log_call
        def get_details(self):
            return f"{self.name} {self.salary} Team Size:{self.team_size}"
mgr=Manager("Divya",75000,5)
print(mgr.get_details())
# Testing Bonus Challenge (@salary.setter)
mgr.salary = -5000  # Prints "Invalid salary" and retains 75000
#Bonus:
class Employees:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self,value):
        if value < 0:
            print("Invalid Salary")
        else:
            self._salary=value
    @property
    def annual_salary(self):
        return self._salary * 12
emp=Employees("Arun",30000)
print(emp.salary)
print(emp.annual_salary)# 360000 (accessed like an attribute, not a method)
emp.salary=-5000 #Invalid salary
    