print("Helloworld","python 3.13")
name="Aaditya"
age="25"
salary=25000
print(name,age,salary)
print(type(name))
print(type(age))
print(type(salary))
fruits=["apple","orange","mango","pineapple","grapes"]
print(fruits)
print(type(fruits))
print(len(fruits))
marks={23,45,67,78,89}
print(marks)
print(type(marks))
print(len(marks))
employee={"id":2,"Name":"Aaditya","age":25}
print(employee)
age=int(input("Enter ur age"))
if(age>=18):
    print("you are ELIGIBLE TO VOTE")
else:
    print("you are not eligible to vote")
def addition(a,b):
    result=a+b
    print(result)
addition(10,20)
addition(40,50)
def subtraction(a,b):
    result=a-b
    return result
class Student:
    def __init_(self,name,age):
        self.name=name
        self.age=age
#method:
    def display(self):
        print(self.name)
        print(self.age)



    class Animal:
        def eat(self):
            print("Animal is eating")
    class Dog(Animal):
        def bark(self):
            print("dog is barking")
    d=Dog()
    d.eat()
    d.bark()
class InvalidAgeError(Exception):
 pass

age=15
try:
        if age<18:
            raise InvalidAgeError("age must not be less than 18")
        print("registeration success")

except InvalidAgeError as e:
    print(e)
finally:
    print("Completed")