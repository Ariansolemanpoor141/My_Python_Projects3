import random

target = int(input("Enter target sum (2-12): "))

while True:
    print("Rolling the dice...")
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    print(f"You rolled a {die1} and a {die2}. Sum: {total}")

    if total == target:
        print("Congratulations!")
        break
