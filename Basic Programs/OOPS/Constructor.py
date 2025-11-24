
# Constructor
# class Person:
#     def __init__(self):
#         self.x = 10
#
# p = Person()
# print(p.x)

class Animal: #class is blueprint
       def __init__(self): #initalization method
           self.x=10
p=Animal()  #object creation
print(p.x)
  #1) Default Constructor
class Person:
    def __init__(self):   #defining methods
        self.a=10
        self.b="unknown"
        self.age=10
obj=Person()        #object creation
print(obj.a)
print(obj.age)
print(obj.b)

# Parametrized constructor

class Student:
     def __init__(self,name,age):
         self.name=name
         self.age=age
obj=Student("Hari","20")
print(obj.name)
print(obj.age)

#Default Arguments


class Dog:
    def __init__(self,bread="female",type="puppy"):
        self.bread=bread
        self.type=type
obj=Dog()
obj2=Dog("black","male")
print(obj.bread,obj.type)
print(obj2.bread,obj2.type)

#using new ()
