# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operation_count
    operation_count += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    global operation_count
    operation_count += 1
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return "Hello, " + name

def show_details(name, course):
    return f"Name: {name}, Course: {course}"

def scope_demo():
    local_message = "This is a local variable."
    print(local_message)

def main():
    global operation_count

    while True:
        print("\n--- RECURSIVE TOOLKIT ---")
        print("1. Fibonacci sequence")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Function arguments and scope")
        print("6. Lambda, filter and map pipeline")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            n = int(input("Enter number of terms: "))
            if n < 0 or n > 30:
                print("Enter a value from 0 to 30.")
            else:
                print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial:", factorial(n))
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Enter value to search: "))
            print("Index:", recursive_binary_search(values, target))
        elif choice == "5":
            print(greet())
            print(greet(name=input("Enter name: ")))
            print(show_details(course="Python", name=input("Enter name: ")))
            scope_demo()
            print("Global operation count:", operation_count)
        elif choice == "6":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            clean = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, clean))
            squared = list(map(lambda x: x ** 2, evens))
            discounted = list(map(lambda x: round(x * 0.90, 2), clean))
            print("After removing negatives:", clean)
            print("Even values:", evens)
            print("Squared even values:", squared)
            print("Values after 10% discount:", discounted)
        elif choice == "0":
            print("Exiting toolkit.")
            break
        else:
            print("Invalid choice. Try again.")

    print("Total recursive operations executed:", operation_count)

if __name__ == "__main__":
    main()
