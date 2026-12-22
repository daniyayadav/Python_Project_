# Name: Daniya Yadav
# Roll Number: RU-25-10441

operations = 0

def fib(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operations
    operations += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    global operations
    operations += 1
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

def describe(message="Hello", punctuation="!"):
    return message + punctuation

def main():
    global operations
    while True:
        print("\\n1 Fibonacci  2 Factorial  3 Recursive list sum  4 Binary search")
        print("5 Scope/default/keyword demo  6 Data pipeline  0 Exit")
        choice = input("Choice: ")
        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("Index (0-30): "))
                if not 0 <= n <= 30: raise ValueError
                print("Fibonacci:", fib(n))
            elif choice == "2":
                n = int(input("Non-negative number (0-900): "))
                if not 0 <= n <= 900: raise ValueError
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Integers separated by spaces: ").split()))
                print("Sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", values, "Index:", binary_search(values, target))
            elif choice == "5":
                print(describe(), describe(message="Python", punctuation=" is fun."))
                local_value = "This variable is local to main()."
                print(local_value)
                print("Global operation counter:", operations)
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                discounted = list(map(lambda x: round(x * 0.9, 2), evens))
                squared = list(map(lambda x: round(x ** 2, 2), clean))
                print("Non-negative:", clean, "Even:", evens)
                print("10% discounted evens:", discounted, "Squares:", squared)
            else:
                print("Invalid choice.")
        except (ValueError, RecursionError) as error:
            print("Invalid input or recursion limit:", error)
        print("Operations executed so far:", operations)

if __name__ == "__main__":
    main()
