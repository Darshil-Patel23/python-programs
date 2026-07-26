"""
Practical 29 : Calculator Module and Import Demo
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
# Uses the calculator module (calculator.py) kept in the misc folder.
# The module defines add, subtract, multiply and divide functions.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

if __name__ == "__main__":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Addition       :", add(a, b))
    print("Subtraction    :", subtract(a, b))
    print("Multiplication :", multiply(a, b))
    print("Division       :", divide(a, b))
