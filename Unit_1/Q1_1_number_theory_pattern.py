# Name: Daniya Yadav
# Roll Number: RU-25-10441
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors, divisor = [], 2
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def main():
    while True:
        print("\\n1. Prime factors and prime check")
        print("2. Armstrong and palindrome check")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Future option")
        print("0. Exit")
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Enter a valid integer.")
            continue
        if choice == 0:
            break
        elif choice == 1:
            try:
                n = int(input("Enter a positive integer: "))
                if n < 1:
                    raise ValueError
            except ValueError:
                print("Invalid positive integer.")
                continue
            print("Prime:", is_prime(n))
            print("Prime factors:", prime_factors(n) if n > 1 else "None")
        elif choice == 2:
            try:
                n = int(input("Enter a non-negative integer: "))
                if n < 0:
                    raise ValueError
            except ValueError:
                print("Invalid integer.")
                continue
            digits = str(n)
            armstrong = sum(int(d) ** len(digits) for d in digits) == n
            print("Armstrong:", armstrong)
            print("Palindrome:", digits == digits[::-1])
        elif choice == 3:
            try:
                a, b = int(input("First integer: ")), int(input("Second integer: "))
            except ValueError:
                print("Invalid integer.")
                continue
            g = gcd(a, b)
            print("GCD:", g)
            print("LCM:", abs(a * b) // g if g else 0)
        elif choice == 4:
            rows = int(input("Number of rows (1-9): "))
            if not 1 <= rows <= 9:
                print("Rows must be from 1 to 9.")
                continue
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        elif choice == 5:
            pass
            print("This option is reserved for a future feature.")
        else:
            print("Invalid choice.")
            continue

if __name__ == "__main__":
    main()
