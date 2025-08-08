# 4 main principles of oop

# 1. Encapsulation- bundling data and restricting access
# 2. Abstraction- hiding complexity and exposing only necessary details
# 3. Inheritance- inheriting attribute from the parent class
# 4. Polymorphism- overriding

# #Encapsulation
# class Person:
#     def _init_(self, name, age):
#         self.name = name
#         self.__age = age

#     def get_age(self):
#         return self.__age
    
# #Abstraction
# class Car:
#     def start_engine(self):
#         print("Engine started")

#     def drive(self):
#         print("Car is driving")

# my_car = Car()
# my_car.start_engine()
# my_car.drive()

# #Inheritance
# #Parent class
# class Vehicle:
#     def __init__(self, brand):
#         self.brand = brand #this attribute (brand)

#     def start(self):
#         print(f"{self.brand} vehicle started") #this is a method

# #Child class that inherits from the vehicle
# class Car(Vehicle):
#     def __init__(self, brand, model):
#         super().__init__(brand) # Inherit the brand from Vehicle (parent attribute)
#         self.model = model # add new attribute specific to car

#     def display_info(self):
#         print(f"Car: {self.brand}, Model: {self.model}")

# #Creating an object of the car class
# my_car = Car("IVM", "Ikenga")
# my_car.start() # Ouput: IVM vehicle started
# my_car.display_info() #Output: Car: IVM, Model: Ikenga

# #Polymorphism Example
# #Parent class
# class Animal:
#     def sound(self):
#         return "Some generic animal sound"

# #Child class Dog overriding the sound method
# class Dog(Animal):
#     def sound(self):
#         return "Bark"
    
# #Child class Cat overriding the sound method
# class Cat(Animal):
#     def sound(self):
#         return "Meow"

# # Creating instances of each class
# my_dog = Dog()
# my_cat = Cat()

# #calling tha sound method
# print(my_dog.sound())
# print(my_cat.sound())

# #Method overloading- when you create multiple methods with the same name, but different types of parameters
# class Calculator:
#     def add(self, a, b=0, c=0):
#         return a + b + c

# #creat an instance calculator    
# calc = Calculator()

# #call the add method with diffrent numbers of arguments
# print(calc.add(5)) 
# print(calc.add(5, 10))
# print(calc.add(5, 10, 15))

# #*args for dynamic parameter
# class Calculator:
#     def add(self, *args):
#         return sum(args)
    
# #creat an instance calculator    
# calc = Calculator()

# #call the add method with diffrent numbers of arguments
# print(calc.add(5)) 
# print(calc.add(5, 10))
# print(calc.add(5, 10, 15,))

# #Constractor in OOP
# class Student:
#     def __init__(self, name, grade): #the constractor method
#         self.name = name        # setting the name when the object is created
#         self.grade = grade      # setting the grade when the object is created

# #creating a new student object
# student1 = Student("Alice", "A")

# #Accessing the student's details
# print(student1.name)
# print(student1.grade)

# #Destructor in OOP- use to destroy an object __del__
# class Demo:
#     def __init__(self):
#         print("Constructor called")
    
#     def __del__(self):
#         print("Destructor called")

# obj = Demo()
# del obj #Explicitly calling the destructor

# #What is class?
# class Car:
#     def __init__(self, make, model):
#         self.make = make #brand of the car like IVM
#         self.model = model #specific model, like ikenga

#     def display_info(self):
#        print(f"Car: {self.make}, Model: {self.model}")

# #What is object?- it "my_car"
# my_car = Car("TOYOTA", "FORTUNER")
# my_car.display_info()

# #Static Method- you can call directly from the class without creating an object
# class MathOperations:
#     @staticmethod #this tells python it's a static method
#     def add(a, b):
#         return a + b 
    
# # we don't need to create an object of the class to use the static method. 
# result = MathOperations.add(5, 3)
# print(result)

# #Difference between a class variable and Instance Variable
# class MyClass:
#     class_var = "I am a class variable"

#     def __init__(self, instance_var):
#         self.instance_var = instance_var #instance variable

# #Does python support Multiple inheritance?
# class Parent1:
#     def display1(self):
#         print("Parent1")

# class Parent2:
#     def display2(self):
#         print("Parent2")

# class Child(Parent1, Parent2):
#     pass

# child = Child()
# child.display2()

#Difference between an abstract class and an interface
#abstract class- special type of class that you cannot create an object from. 
#interface- 

from abc import ABC, abstractmethod

#Abstract Class
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass # this is an abstract method, no implementation

    def sleep(self):
        return "sleeping..." #this is a regular method with implementation

#subclass that implements the abstract method
class Dog(Animal):
    def sound(self):
        return "Bark" #implemetation of the abstract method

class Cat(Animal):
    def sound(self):
        return "Meow" #this is another implementation of the abstract method


#using the classes
my_dog = Dog()
print(my_dog.sound())
print(my_dog.sleep())

my_cat = Cat()
print(my_cat.sound())
print(my_cat.sleep())
 