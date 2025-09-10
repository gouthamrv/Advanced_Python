#Factorial of a number using recursion
def factorial(n):
    if n < 0:
        return "Invalid input"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Test the factorial function
if __name__ == "__main__":
    for n in range(0, 11):
        print(f"Factorial of {n} is {factorial(n)}")
