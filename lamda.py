def is_even(num):
    return num % 2 == 0

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Filter even numbers using the is_even function
even_numbers = list(filter(is_even, numbers))
print("Original numbers:", numbers)
print("Even numbers:", even_numbers)
even_numbers_lambda = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers using lambda:", even_numbers_lambda)

#map function to square numbers
squared_numbers = list(map(lambda x: x ** 2, numbers))
print("Squared numbers:", squared_numbers)

#reduce function to compute the product of numbers
from functools import reduce
product = reduce(lambda x, y: x + y, numbers)
print("Product of all numbers:", product)

