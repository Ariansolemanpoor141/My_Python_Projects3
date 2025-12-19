def square(n):
    for i in range(n):
        print("⭐️" * n)

def triangle(n):
    for i in range(1, n + 1):
        spaces = " " * (n - i)
        stars = "⭐️" * i
        print(spaces + stars)

def diamond(n):
    for i in range(1, n + 1):
        spaces = " " * (n - i)
        stars = "⭐️" * i
        print(spaces + stars)
    for i in range(n - 1, 0, -1):
        spaces = " " * (n - i)
        stars = "⭐️" * i
        print(spaces + stars)

print("Choose a pattern:")
print("1. Square")
print("2. Triangle")
print("3. Diamond")

choice = int(input("Enter your choice (1-3): "))
n = int(input("Enter size n: "))

if choice == 1:
    square(n)
elif choice == 2:
    triangle(n)
elif choice == 3:
    diamond(n)
else:
    print("Invalid choice!")
