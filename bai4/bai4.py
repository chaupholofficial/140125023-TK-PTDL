# Question 4: Random an integer in [-100, 100], check positive/negative and whether it has two digits
import random

number = random.randint(-100, 100)
print("Random number:", number)

if 10 <= number <= 99:
    print(f"{number} is a positive number and has 2 digits.")
elif -99 <= number <= -10:
    print(f"{number} is a negative number and has 2 digits.")
elif number > 0:
    print(f"{number} is a positive number and does NOT have 2 digits.")
elif number < 0:
    print(f"{number} is a negative number and does NOT have 2 digits.")
else:
    print(f"{number} is neither positive nor negative (zero) and does NOT have 2 digits.")