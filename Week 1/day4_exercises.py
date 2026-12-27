
# Day 4 - Conditional and Loop Exercises
# Samsung Solve for Tomorrow

# Exercise 1: Check Even or Odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Exercise 2: Find Largest Number

a = 15
b = 30
c = 25

if a > b and a > c:
    print("Largest:", a)
elif b > a and b > c:
    print("Largest:", b)
else:
    print("Largest:", c)

# Exercise 3: Check Student Eligibility

age = int(input("\nEnter your age: "))

if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

# Exercise 4: Print Numbers from 1 to 10

for i in range(1, 11):
    print(i)

# Exercise 5: Calculate Total and Average

marks = [80, 85, 90, 75, 70]

total = 0

for mark in marks:
    total += mark

average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)