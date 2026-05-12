import math

input("""This is a simple math calculator. 
And these are the math operations you can use: 
-'pow' for to-the-power-of,
-'root' for square root,
-'+' for addition,
-'-' for subtraction, 
-'*' for multiplication,
-'/' for division,
-'circle' for area of a circle,
-'weight' for weight of an object. """)

op = input("Enter operation: ")

def raise_to_power():
    num1 = float(input("This is your base number: "))
    num2 = float(input("This is your exponent: "))
    result = 1
    for index in range(int(num2)):
        result = result * num1

    print("This is your answer: ", result)

def square_root(num):
    return math.sqrt(num)

def area_of_circle(num):
    area_of_circle = math.pi * (num **2)
    print(area_of_circle)

def weight_of_object(num):
    gravity = 9.81
    result = num * gravity
    return result

if op == "root":
     num = float(input("What's your number? "))
     result = math.sqrt(num)
     print("This is the square root of your number", result)

elif op == "pow":
    raise_to_power()

elif op == "+":
     num1 = float(input("Enter the first number: "))
     num2 = float(input("Enter the second number: "))
     print("This is your answer,", (num1 + num2))

elif op == "-":
     num1 = float(input("Enter the first number: "))
     num2 = float(input("Enter the second number: "))
     print("This is your answer,", (num1 - num2))

elif op == "*":
     num1 = float(input("Enter the first number: "))
     num2 = float(input("Enter the second number: "))
     print("This is your answer.",(num1 * num2))

elif op == "/":
     num1 = float(input("Enter the first number: "))
     num2 = float(input("Enter the second number: "))
     print("This is your answer.",(num1 / num2))

elif op == "circle":
    num = float(input("Enter the radius of the circle: "))
    print("This is your answer.", area_of_circle(num))

elif op == "weight":
    num = float(input("Enter the mass of the object: "))
    print(round(weight_of_object(num),2))

else:
     print("Invalid")