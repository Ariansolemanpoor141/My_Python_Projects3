n = int(input("Enter number of scores: "))
total = 0

for i in range(n):
    score = float(input(f"Enter score {i+1}: "))
    total += score

average = total / n
print("average:", average)
