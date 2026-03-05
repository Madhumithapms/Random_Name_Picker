import random

names = []

n = int(input("Enter number of names: "))

for i in range(n):
    name = input("Enter name: ")
    names.append(name)

print("Names list:", names)

winner = random.choice(names)

print("Selected person:", winner)
