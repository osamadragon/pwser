#!/usr/bin/env python3


def main() -> None:
    try:
        num = float(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    if num < 0:
        print("This number is negative.")
    elif num > 0:
        print("This number is positive.")
    else:
        print("This number is both positive and negative.")


if __name__ == "__main__":
    main()

