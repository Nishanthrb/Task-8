# LAMBDA TASKS

# 1. Write a lambda function to add two numbers
add = lambda a, b: a + b
print("Addition:", add(10, 20))

# 2. Write a lambda function to find the square of a number
square = lambda x: x ** 2
print("Square:", square(5))

# 3. Write a lambda function to find the cube of a number
cube = lambda x: x ** 3
print("Cube:", cube(4))

# 4. Write a lambda function to check whether a number is even or odd
even_odd = lambda x: "Even" if x % 2 == 0 else "Odd"
print("Number Type:", even_odd(7))

# 5. Write a lambda function to find the largest of two numbers
largest = lambda a, b: a if a > b else b
print("Largest Number:", largest(15, 20))


# FILTER TASKS

# 1. Filter even numbers from a list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)

# 2. Filter odd numbers from a list
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print("Odd Numbers:", odd_numbers)

# 3. Filter numbers greater than 10
numbers = [5, 12, 7, 15, 20, 3]
greater_than_10 = list(filter(lambda x: x > 10, numbers))
print("Numbers Greater Than 10:", greater_than_10)

# 4. Filter positive numbers from a list
numbers = [-5, 10, -2, 8, 0, 15]
positive_numbers = list(filter(lambda x: x > 0, numbers))
print("Positive Numbers:", positive_numbers)

# 5. Filter numbers divisible by 5
numbers = [10, 12, 15, 18, 20, 25]
divisible_by_5 = list(filter(lambda x: x % 5 == 0, numbers))
print("Numbers Divisible by 5:", divisible_by_5)


# MAP TASKS

# 1. Use map() to find squares of a list of numbers
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print("Squares:", squares)

# 2. Use map() to double all numbers in a list
doubles = list(map(lambda x: x * 2, numbers))
print("Doubled Numbers:", doubles)

# 3. Use map() to add 5 to each element in a list
add_five = list(map(lambda x: x + 5, numbers))
print("Add 5:", add_five)

# 4. Use map() to find cubes of numbers in a list
cubes = list(map(lambda x: x ** 3, numbers))
print("Cubes:", cubes)

# 5. Use map() to convert numbers into strings
string_numbers = list(map(lambda x: str(x), numbers))
print("String Numbers:", string_numbers)


# COMBINED MAP + FILTER TASKS

# 1. Filter even numbers and find their squares
numbers = [1, 2, 3, 4, 5, 6]
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))
print("Squares of Even Numbers:", result)

# 2. Filter odd numbers and double them
result = list(map(lambda x: x * 2, filter(lambda x: x % 2 != 0, numbers)))
print("Double of Odd Numbers:", result)

# 3. Filter numbers greater than 5 and find their cubes
numbers = [2, 4, 6, 8, 10]
result = list(map(lambda x: x ** 3, filter(lambda x: x > 5, numbers)))
print("Cubes of Numbers Greater Than 5:", result)

# 4. Filter positive numbers and add 10 to each number
numbers = [-5, 3, -2, 7, 10]
result = list(map(lambda x: x + 10, filter(lambda x: x > 0, numbers)))
print("Positive Numbers + 10:", result)

# 5. Filter numbers divisible by 3 and multiply them by 2
numbers = [3, 4, 6, 9, 10, 12]
result = list(map(lambda x: x * 2, filter(lambda x: x % 3 == 0, numbers)))
print("Divisible by 3 and Multiplied by 2:", result)
