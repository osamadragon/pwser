#!/usr/bin/env python3


def to_number(text):
    try:
        return int(text)
    except ValueError:
        return float(text)


try:
    first = to_number(input("Enter the first number:\n"))
    second = to_number(input("Enter the second number:\n"))
except ValueError:
    print("Invalid input: please enter a valid number.")
else:
    result = first * second
    print(f"{first} x {second} = {result}")
    if result > 0:
        print("The result is positive.")
    elif result < 0:
        print("The result is negative.")
    else:
        print("The result is positive and negative.")