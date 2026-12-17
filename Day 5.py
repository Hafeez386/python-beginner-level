import random
# for loop

# fruits = ["apple", "banana", "cherry"]
# for fruit in fruits:
#     print(fruit)    
#     print(fruit + " is delicious!" )
# print(fruits)

# average student height

# students_heights = input("Input a list of student heights: ").split()
# for n in range(0, len(students_heights)):
#     students_heights[n] = int(students_heights[n])
# print(students_heights)

# total_height = 0
# for height in students_heights:
#     total_height += height
# print(total_height)

# number_of_students = 0
# for student in students_heights:
#     number_of_students += 1
# print(number_of_students)

# average_height = round(total_height / number_of_students)
# print(average_height)

# highest score using for loop

# students_scores = input("Input a list of student scores: ").split()
# for n in range(0, len(students_scores)):
#     students_scores[n] = int(students_scores[n])
# print(students_scores)

# highest_score = 0
# for score in students_scores:
#     if score > highest_score:
#         highest_score = score
# print(f"The highest score is: {highest_score}")


# range function using for loop

# total = 0
# for number in range(1, 101):
#     # print(number)
#     total += number
# print(total)

# even numbers using range function

# total = 0
# for number in range(2, 101, 2):
#     total += number
# print(total)

#fizzbuzz using for loop

# for number in range(1, 101):
#     if number % 3 == 0 and number % 5 == 0:
#         print("FizzBuzz")
#     elif number % 3 == 0:
#         print("Fizz")
#     elif number % 5 == 0:
#         print("Buzz")
#     else:
#         print(number)

# pypassword generator using for loop

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#$', '%&*+', '-', '.', '/']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

password_list = []

for char in range(1, nr_letters + 1):
    password_list.append(random.choice(letters))

for char in range(1, nr_symbols + 1):
    password_list.append(random.choice(symbols))

for char in range(1, nr_numbers + 1):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is: {password}")
