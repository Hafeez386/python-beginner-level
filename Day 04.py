import random


#random module allows us to generate random numbers


# random_number = random.randint(1, 100)
# print(random_number)

# random_float = random.random()
# print(random_float)

# love_score = random.randint(1, 100)
# print(f"your love score is {love_score}")

#head or tails game


# random_side = random.randint(0, 1)
# if random_side == 1:
#     print("Heads")
# else:
#     print("Tails")

# python list


# states_of_america = ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut"]
# print(states_of_america)
# states_of_america[1] = "Pencilvania"
# print(states_of_america)
# states_of_america.append("New York")
# print(states_of_america)
# states_of_america.extend(["Texas", "Florida"])
# print(states_of_america)

#exercise who's paying

# names_string = input("Give me everybody's names, separated by a comma. ")
# names = names_string.split(", ")

# num_items = len(names)
# random_choice = random.randint(0, num_items - 1)
# print(f"{names[random_choice]} is going to buy the meal today!")


#rock paper scissors game

rock = '''
    _______
----'   ____)
       (_____)
       (_____)
----'__(____)

'''

paper = '''
    _______
----'   ____)
          (_____)
          (_____)
----'__(____)

'''
scissors = '''
    _______
----'   ____)
          (_____)
          (_____)
----'__(____)

'''
games_images = [rock, paper, scissors]
user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

if user_choice >= 3 or user_choice < 0:
    print("You typed an invalid number, you lose!")
else:
    print(games_images[user_choice])

    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(games_images[computer_choice])


    if user_choice == 0 and computer_choice == 2:
        print("You win!")
    elif user_choice == 2 and computer_choice == 0:
        print("You lose!")
    elif computer_choice > user_choice:
        print("You lose!")
    elif user_choice > computer_choice:
        print("You win!")
    else:
        print("It's a draw!")
