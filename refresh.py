# print("Hello, World!")

# #String Example
# name = "John"
# #Integer Example
# age = 25
# #Float Example
# height = 1.75
# #Boolean Example
# is_student = True

# #Print variables values
# print("Name: ",name)
# print("Age: ",age)
# print("Height: ",height)
# print("Is Student?: ",is_student)

# #List Example
# fruits = ["apple", "banana", "cherry"]
# print("List Example:", fruits)
# #Tuple Example
# coordinates = (3, 7)
# print("Tuple Example:", coordinates)
# #Dictionary Example
# person = {"name:" "Alice", "Age:" "25", "is_student:", True}
# print("Dictionary Example:", person)

# #Arithmetic Operators
# num1 = 10
# num2 = 3
# add_result = num1 + num2
# sub_result = num1 - num2
# mul_result = num1 * num2
# div_result = num1 / num2
# mod_result = num1 % num2
# exp_result = num1 ** num2
# print("Addition: ", add_result)
# print("Subtraction: ", sub_result)
# print("Multiplication: ", mul_result)
# print("Division: ", div_result)
# print("Modulus: ", mod_result)
# print("Exponential: ", exp_result)

# #Comparison Operators
# age = 25
# is_adult = age >= 18
# is_teenager = age >=13 and age <18
# print("is adult?:", is_adult)
# print("is teenager?:", is_teenager)

# #Conditional Statement Example
# age = 20
# if age < 18:
#     print("You are a minor, you can't drink")
# elif 18 <= age < 21:
#     print("You are an adult, but not yet allowed to drink")
# else:
#     print("You are a legal adult")

# #For loop Example
# fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print(fruit)
# age = 1, 2, 3, 4, 5
# for i in age:
#     print(i)

# #While loop example
# count = 0
# while count < 5:
#     print("count:", count)
#     count += 1

# #Break Statement Example
# print("ouput with 'breaK': ")
# for i in range (5):
#     if i == 3: 
#         print(f"Encountered 'break' at i={i}")
#         break
#     print(i)

# #Continue Statement Example
# print("\nOuntput with 'continue':")
# for i in range(5):
#     if i == 2:
#         print(f"skipped iteration with 'continue' at i={i}")
#         continue
#     print(i)

#Functions in python
def greet():
    print("Hello, World!")

#call the function to excute
greet()

def check_age(age):
    if age < 18:
        print("You are a minor.")
    elif 18 <= age <21:
        print("You are an adult, but not yet allowed to drink.")
    else: 
        print("You are a legal adult")

#call the function with a specific age
check_age(20)
