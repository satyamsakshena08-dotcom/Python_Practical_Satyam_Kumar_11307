# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 2 | Question: 2.2
operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def add(a, b=0):
    global operations
    operations += 1
    return a + b

def show_details(name, course="Python"):
    global operations
    operations += 1
    print(f"{name} is learning {course}")

print("1. Fibonacci  2. Factorial  3. List sum  4. Binary search")
choice = input("Choose: ")

try:
    if choice == "1":
        n = int(input("Enter n (0-20): "))
        if not 0 <= n <= 20: raise ValueError("Enter a value from 0 to 20.")
        print([fibonacci(i) for i in range(n)])
    elif choice == "2":
        n = int(input("Enter n (0-20): "))
        if not 0 <= n <= 20: raise ValueError("Enter a value from 0 to 20.")
        print("Factorial:", factorial(n))
    elif choice == "3":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(nums))
    elif choice == "4":
        nums = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
        target = int(input("Target: "))
        print("Sorted list:", nums)
        print("Index:", binary_search(nums, target))
    else:
        print("Invalid choice.")
except ValueError as error:
    print("Input error:", error)

print("\nFunction examples:")
print("Add:", add(5, b=3))
show_details("Satyam", course="Python")
data = list(map(int, input("Enter values for pipeline: ").split()))
cleaned = list(filter(lambda x: x >= 0, data))
evens = list(filter(lambda x: x % 2 == 0, cleaned))
transformed = list(map(lambda x: round(x * 0.90, 2), evens))
squared = list(map(lambda x: x ** 2, evens))
print("Cleaned:", cleaned)
print("Even values:", evens)
print("10% discounted even values:", transformed)
print("Squared even values:", squared)
print("Operations executed:", operations)
