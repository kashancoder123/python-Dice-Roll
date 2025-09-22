import random

# Input: number of sides and number of rolls
n = int(input("Enter the number of sides on the die: "))
rolls = int(input("Enter ohw many times to roll the die:"))

print("\nRolling the die...")
for i in range(rolls):
    outcome = random.randint(1, n)
    print(f"Roll {i + 1}: {outcome}")