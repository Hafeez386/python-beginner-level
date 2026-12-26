#if else statement

# print("welcome to the rollercoaster!")
# height = int(input("what is your height in cm? "))
# if height >= 120:
#     print("you can ride the rollercoaster!")
# else:
#     print("sorry, you have to grow taller before you can ride.")


#even odd number checker

# number = int(input("Which number do you want to check? "))
# if number % 2 == 0:
#     print("This is an even number.")
# else:
#     print("This is an odd number.")

#if else statement with multiple conditions logical operators


# print("welcome to the rollercoaster!")
# height = int(input("what is your height in cm? "))
# age = int(input("what is your age? "))
# if height >= 120:
#     print("you can ride the rollercoaster!")
#     if age < 12:
#         print("please pay $5.")
#     elif age <= 18:
#         print("please pay $7.")
#     if age >= 45 and age <= 55:
#         print("you can ride for free.")
#     else:
#         print("please pay $12.")
# else:
#     print("sorry, you have to grow taller before you can ride.")


#   BMI 2.0 calculator

# height = float(input("enter your height in m: "))
# weight = float(input("enter your weight in kg: "))
# bmi = round(weight / (height ** 2), 2)

# if bmi < 18.5:
#     print(f"Your BMI is {bmi}, you are underweight.")
# elif bmi < 25:
#     print(f"Your BMI is {bmi}, you have a normal weight.")
# elif bmi < 30:
#     print(f"Your BMI is {bmi}, you are slightly overweight.")
# elif bmi < 35:
#     print(f"Your BMI is {bmi}, you are obese.")
# else:
#     print(f"Your BMI is {bmi}, you are extremely obese.")


#leap year checker

# year = int(input("Which year do you want to check? "))
# if year % 4 == 0:
#     if year % 100 == 0:
#         if year % 400 == 0:
#             print(f"{year} is a leap year.")
#         else:
#             print(f"{year} is not a leap year.")
#     else:
#         print(f"{year} is a leap year.")
# else:
#     print(f"{year} is not a leap year.")


#pizza order program

# print("Welcome to Python Pizza Deliveries!")
# size = input("What size pizza do you want? S, M, or L ")
# add_pepperoni = input("Do you want pepperoni? Y or N ")
# extra_cheese = input("Do you want extra cheese? Y or N ")

# bill = 0

# if size == "S":
#     bill += 15
# elif size == "M":
#     bill += 20
# else:
#     bill += 25  
    
# if add_pepperoni == "Y":
#     if size == "S":
#         bill += 2
#     else:
#         bill += 3
# if extra_cheese == "Y":
#     bill += 1

# print(f"Your final bill is: ${bill}")


#love calculator

# print("Welcome to the Love Calculator!")
# name1 = input("What is your name? \n")  
# name2 = input("What is their name? \n")

# combined_string = name1 + name2
# lower_case_string = combined_string.lower()

# t_count = lower_case_string.count("t")
# r_count = lower_case_string.count("r")
# u_count = lower_case_string.count("u")
# e_count = lower_case_string.count("e")

# true_count = t_count + r_count + u_count + e_count

# l_count = lower_case_string.count("l")
# o_count = lower_case_string.count("o")
# v_count = lower_case_string.count("v")
# e_count = lower_case_string.count("e")

# love_count = l_count + o_count + v_count + e_count

# score = int(str(true_count) + str(love_count))

# if score < 10 or score > 90:
#     print(f"Your score is {score}, you go together like coke and mentos.")
# elif 40 <= score <= 50:
#     print(f"Your score is {score}, you are alright together.")
# else:
#     print(f"Your score is {score}.")    

#treasure island game

print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input('You\'re at a cross road. Where do you want to go? Type "left" or "right" \n').lower()
if choice1 == "left":
    choice2 = input('You\'ve come to a lake. There is an island in the middle of the lake. Type "wait" to wait for a boat. Type "swim" to swim across. \n').lower()
    if choice2 == "wait":
        choice3 = input("You arrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue. Which colour do you choose? \n").lower()
        if choice3 == "red":
            print("It's a room full of fire. Game Over.")
        elif choice3 == "yellow":
            print("You found the treasure! You Win!")
        elif choice3 == "blue":
            print("You enter a room of beasts. Game Over.")
        else:
            print("You chose a door that doesn't exist. Game Over.")
    else:
        print("You get attacked by an angry trout. Game Over.")
