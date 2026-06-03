nice_weather = True
print("It's a nice day!") if nice_weather else print("It's not a nice day.")
print("go out to walk" if nice_weather else "watch a movie")

#wap to print whether a number is even or odd using ternary operator number = 10
number = 10
print("The number is even.") if number % 2 == 0 else print("The number is odd.")

#wap to find the largest between two numbwers using ternary operator
num1 = 5
num2 = 10
largest = num1 if num1 > num2 else num2
print(f"The largest number is {largest}.")

#wap to swap the two numbers using ternary operator
a = 5
b = 10
a, b = (b, a) if a < b else (a, b)
print(f"After swapping: a = {a}, b = {b}.")

#wap to calculate the income tax as per the given slab using ternary operator
# income slab      tax Rate
# 0 - 500000          0%
# 500000 - 750000     10%
# 750000 - 1000000    20%
# Above 1000000       30%
income = 500000
tax = 0 if income <= 500000 else (income - 500000) * 0.1 if income <= 750000 else (income - 750000) * 0.2 + 25000 if income <= 1000000 else (income - 1000000) * 0.3 + 75000
print(f"The income tax is {tax}.")

#wap to display a serious that is divible by 7 using ternary operator
number = 21
print(f"The number {number} is divisible by 7.") if number % 7 == 0 else print(f"The number {number} is not divisible by 7.")