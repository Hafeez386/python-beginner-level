# Hangman Game

import random
from hangman_words import word_list


chosen_word = random.choice(word_list)
word_length = len(chosen_word)

end_of_game = False
lives = 6

from hangman_art import logo, stages
print(logo)

print(f'Pssst, the solution is {chosen_word}.')
Display = []
word_length = len(chosen_word)

for _ in range(word_length):
    Display += "_"
print(Display)


while not end_of_game:
    guess = input("Guess a letter: ").lower()

    if guess in Display:
        print(f"You've already guessed {guess}")

    for position in range(word_length):
        letter = chosen_word[position]
        if letter == guess:
            Display[position] = letter

    if guess not in chosen_word:
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        lives -= 1
        if lives == 0:
            end_of_game = True
            print("You lose.")

    print(f"{' '.join(Display)}")

    if "_" not in Display:
        end_of_game = True
        print("You win.")

    if lives > 0:
        print(stages[lives - 1])
    else:
        print(stages[0])
