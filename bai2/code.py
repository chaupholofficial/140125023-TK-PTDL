# Question 3: Random an integer and check whether it has two or three digits
import random

number = random.randint(-1500, 1500)
abs_number = abs(number)

print("Random number:", number)

if 10 <= abs_number <= 99:
    print(f"{number} has 2 digits.")
elif 100 <= abs_number <= 999:
    print(f"{number} has 3 digits.")
else:
    print(f"{number} does NOT have 2 or 3 digits.")