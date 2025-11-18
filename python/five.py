# function complete coverage
# eg 1 simple function
def greet(name):
    print(f"Hello, {name}! Welcome to the program.")
    
greet("Alice")

# eg 2 func with parameters and return value
def add(a, b):
    return a + b
sum_result = add(5, 7)
print(f"Sum: {sum_result}")

# eg 2a func with parameters and return value
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("John")
greet_person("Alice")

# Example 3: Function with return value
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(f"5 + 3 = {result}")


# Example 4: Multiple parameters
def calculate_area(length, width):
    area = length * width
    return area

room_area = calculate_area(10, 5)
print(f"Room area: {room_area} sq units")

print("===================✅ FUNCTION COMPLETE========================")

# Advanced Functions

# Example 5: Default parameters
def greet_user(name, greeting="Hello"):
    print(f"{greeting}, {name}!")
    
greet_user("John")  # Uses default greeting
greet_user("Alice", "Hi")  # Custom greeting

# 6 keyword arguments
def create_person(name, age, city):
    print(f"{name}, {age} years old, from {city}")
    
create_person(age=30, city="New York", name="Bob")
create_person(name="200e", city="Los Angeles", age=25)

# Example 7: Variable arguments (*args)
def print_all(*args):
    print("Arguments:", args)
    for arg in args:
        print(arg)

print_all("apple", "banana", "cherry")
print_all(1, 2, 3, 4, 5)


[print("===================✅ ADVANCED FUNCTION COMPLETE========================")]

#  Lambda Functions/
# basic lambda function
square = lambda x: x * x
print(f"Square of 5: {square(5)}")

# lambda with multiple arguments
add = lambda a, b: a + b
print(f"Sum of 3 and 4: {add(3, 4)}")

# lamda in practcal use
number = [1, 2, 3, 4, 5]

squared_numbers = list(map(lambda x: x ** 2, number))
print(f"Squared numbers: {squared_numbers}")