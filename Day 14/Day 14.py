import random

from game_data import data


def format_data(account):
    """Return an account in a readable format."""
    account_name = account["name"]
    account_description = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_description}, from {account_country}"


def check_answer(guess, a_followers, b_followers):
    """Return whether the guess identifies the account with more followers."""
    if a_followers > b_followers:
        return guess == "a"
    return guess == "b"


score = 0
game_should_continue = True
account_a = random.choice(data)
account_b = random.choice(data)

while account_a == account_b:
    account_b = random.choice(data)

while game_should_continue:
    print(f"Compare A: {format_data(account_a)}.")
    print(f"Against B: {format_data(account_b)}.")

    guess = input("Who has more followers? Type 'A' or 'B': ").lower()

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]
    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    if is_correct:
        score += 1
        print(f"You're right! Current score: {score}.")
        account_a = account_b
        account_b = random.choice(data)
        while account_a == account_b:
            account_b = random.choice(data)
        print()
    else:
        game_should_continue = False
        print(f"Sorry, that's wrong. Final score: {score}.")