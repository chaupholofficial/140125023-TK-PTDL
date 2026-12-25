# Question 10: Random an integer in [10, 150] and normalize it into [0, 1]
import random

min_val = 10
max_val = 150

number = random.randint(min_val, max_val)
normalized = (number - min_val) / (max_val - min_val)

print("Random number:", number)
print(f"Normalized value in [0, 1]: {normalized:.4f}")