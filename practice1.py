import sys

#Fibbonacci function using recursion
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Test the fibonacci function
if __name__ == "__main__":
    for n in range(0,11):
        print(f"Fibonacci of {n} is {fibonacci(n)}")

    print("Recursion limit set to:", sys.getrecursionlimit())
    sys.setrecursionlimit(1500)  # Increase recursion limit if needed
    print("New recursion limit set to:", sys.getrecursionlimit())
    print(f"Fibonacci of {n} after increasing recursion limit is {fibonacci(n)}")
    print("Recursion limit is now sufficient for larger Fibonacci numbers.")        