# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def factorial(number):
    global operation_count
    operation_count += 1
    if number <= 1:
        return 1
    return number * factorial(number - 1)

def fibonacci(number):
    global operation_count
    operation_count += 1
    if number <= 1:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)

def recursive_sum(values):
    global operation_count
    operation_count += 1
    if len(values) == 0:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low, high):
    global operation_count
    operation_count += 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return recursive_binary_search(values, target, low, middle - 1)
    return recursive_binary_search(values, target, middle + 1, high)

def greet(name="Student"):  # Default argument
    return "Hello " + name

def add(first, second=0):  # Default and keyword arguments can be used
    return first + second

def show_local_scope():
    message = "This is a local variable"
    print(message)

print("1. Factorial")
print("2. Fibonacci sequence")
print("3. Recursive list sum")
print("4. Recursive binary search")
print("5. Data transformation pipeline")
choice = input("Choose an option: ")

if choice == "1":
    number = int(input("Enter a non-negative integer: "))
    if number < 0:
        print("Enter a non-negative integer.")
    else:
        print("Factorial:", factorial(number))

elif choice == "2":
    terms = int(input("Enter number of terms: "))
    if terms < 0:
        print("Enter a non-negative number.")
    else:
        print("Fibonacci:", [fibonacci(i) for i in range(terms)])

elif choice == "3":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print("Recursive sum:", recursive_sum(numbers))

elif choice == "4":
    numbers = sorted(list(map(int, input("Enter sorted numbers separated by spaces: ").split())))
    target = int(input("Enter value to search: "))
    position = recursive_binary_search(numbers, target, 0, len(numbers) - 1)
    print("Sorted list:", numbers)
    print("Position:", position)

elif choice == "5":
    numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
    cleaned = list(filter(lambda value: value >= 0, numbers))
    even_numbers = list(filter(lambda value: value % 2 == 0, cleaned))
    discounted = list(map(lambda value: value * 0.90, even_numbers))
    squared = list(map(lambda value: value ** 2, even_numbers))
    print("Original list:", numbers)
    print("After removing negatives:", cleaned)
    print("Even numbers:", even_numbers)
    print("After 10% discount:", discounted)
    print("Squared even numbers:", squared)

else:
    print("Invalid choice.")

print(greet(name="Abhishek"))  # Keyword argument
print("Addition:", add(10, second=5))
show_local_scope()
print("Global operation counter:", operation_count)
