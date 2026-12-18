# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

import math

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime factors and prime check")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid pattern")
    print("5. Future option")
    print("0. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Enter a number.")
        continue

    if choice == 0:
        print("Program ended.")
        break

    elif choice == 1:
        try:
            number = int(input("Enter a positive integer: "))
        except ValueError:
            print("Please enter an integer.")
            continue

        if number <= 0:
            print("Number must be positive.")
            continue

        temp = number
        factors = []
        divisor = 2
        while divisor <= temp:
            if temp % divisor == 0:
                factors.append(divisor)
                temp //= divisor
            else:
                divisor += 1

        is_prime = len(factors) == 1 and factors[0] == number
        print("Prime factors:", factors)
        print("Prime check:", "Prime" if is_prime else "Not Prime")

    elif choice == 2:
        try:
            number = int(input("Enter a non-negative integer: "))
        except ValueError:
            print("Please enter an integer.")
            continue

        if number < 0:
            print("Number must be non-negative.")
            continue

        digits = str(number)
        armstrong_sum = sum(int(digit) ** len(digits) for digit in digits)
        print("Armstrong check:", "Armstrong" if armstrong_sum == number else "Not Armstrong")
        print("Palindrome check:", "Palindrome" if digits == digits[::-1] else "Not Palindrome")

    elif choice == 3:
        try:
            first = int(input("Enter first integer: "))
            second = int(input("Enter second integer: "))
        except ValueError:
            print("Please enter integers.")
            continue

        gcd_value = math.gcd(first, second)
        lcm_value = 0 if first == 0 or second == 0 else abs(first * second) // gcd_value
        print("GCD:", gcd_value)
        print("LCM:", lcm_value)

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))
        except ValueError:
            print("Please enter an integer.")
            continue

        if rows <= 0:
            print("Rows must be positive.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass
        print("This option is reserved for future use.")

    else:
        print("Invalid choice. Try again.")
