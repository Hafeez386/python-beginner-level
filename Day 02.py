#print("Hello" [1])
#Data types
#strings
#integers
#floats
#boolean True or False


# type conversion()
# two_digit_number = input("Type a two digit number: ")
# # print(type(two_digit_number))

# first_digit = two_digit_number[0]
# second_digit = two_digit_number[1]

# print(int(first_digit) + int(second_digit))


# print(3 / 3 + 3 * 3 - 3)

# # Body mass index from the user input of height and weight
# height = input("Enter your height in m: ")
# weight = input("Enter your weight in kg: ")

# # Convert the input to float
# height = float(height)
# weight = int(weight)

# # Calculate the BMI
# bmi = weight / (height ** 2)
# int_bmi = int(bmi)
# # Print the result
# print(int_bmi)


# score = 0
# height = 1.8
# #f-strings
# print(f"your score is {score}, your height is {height},")


# age = input("What is your current age? ")
# age_as_int = int(age)

# years_remaining = 60 - age_as_int
# days_remaining = years_remaining * 365
# weeks_remaining = years_remaining * 52
# months_remaining = years_remaining * 12

# print(f"You have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left.")

#tip calculator
print("Welcome to the tip calculator.")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
tip_as_percent = tip / 100
total_tip_amount = bill * tip_as_percent
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount = round(bill_per_person, 2)
print(f"Each person should pay: ${final_amount}")
