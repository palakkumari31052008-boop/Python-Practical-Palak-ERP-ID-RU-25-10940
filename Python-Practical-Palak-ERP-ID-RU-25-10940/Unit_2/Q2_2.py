# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 2
# Question Number: 2.2

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(numbers):
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])

def recursive_binary_search(numbers, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if numbers[mid] == target:
        return mid
    if target < numbers[mid]:
        return recursive_binary_search(numbers, target, low, mid - 1)
    return recursive_binary_search(numbers, target, mid + 1, high)

def greet(name="Student"):
    global operation_count
    operation_count += 1
    print("Hello,", name)

def show_details(name, course):
    global operation_count
    operation_count += 1
    print("Name:", name, "| Course:", course)

def transform_data(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * 0.90, 2), clean))
    squared = list(map(lambda x: x ** 2, evens))
    print("After removing negative numbers:", clean)
    print("Even numbers:", evens)
    print("Values after 10% discount:", discounted)
    print("Squares of even numbers:", squared)

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
    print("4. Recursive binary search  5. Function arguments and scope")
    print("6. Data transformation  0. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        n = int(input("Enter n (0 to 20): "))
        if 0 <= n <= 20:
            print("Fibonacci sequence:", [fibonacci(i) for i in range(n)])
        else:
            print("Enter a value from 0 to 20.")
    elif choice == "2":
        n = int(input("Enter a non-negative number: "))
        if n >= 0:
            print("Factorial:", factorial(n))
        else:
            print("Number cannot be negative.")
    elif choice == "3":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(nums))
    elif choice == "4":
        nums = sorted(map(int, input("Enter sorted numbers separated by spaces: ").split()))
        target = int(input("Enter number to search: "))
        print("Index:", recursive_binary_search(nums, target, 0, len(nums) - 1))
    elif choice == "5":
        greet()
        greet(name="Palak")
        show_details(course="Python", name="Palak")
        print("Total function operations:", operation_count)
    elif choice == "6":
        nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
        transform_data(nums)
    elif choice == "0":
        print("Program ended.")
        break
    else:
        print("Invalid choice. Try again.")
