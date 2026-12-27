import random

from art import logo
from art import vs
from game_data import data

def format_data(account):
    """Takes the account data and returns the printable format."""
    account_name = account['name']
    account_description = account['description']
    account_country = account['country']
    return f"{account_name}, a {account_description}, from {account_country}."

def check_answer(user_guess, a_followers, b_followers):
    """Takes the user's guess and the followers counts and return if they got it right"""
    if a_followers > b_followers:
        return user_guess == "A"
    else:
        return user_guess == "B"

print(logo)
score = 0
game_should_continue = True
ran_2 = random.choice(data)
while game_should_continue:
    ran_1 = ran_2
    ran_2 = random.choice(data)

    if ran_1 == ran_2:
        ran_2 = random.choice(data)
    game_over = False

    print(f"Compare A: {format_data(ran_1)}")
    print(vs)
    print(f"Against B: {format_data(ran_2)}")

    ask = input("Who has more followers? Type 'A' or 'B': ").upper()

    print("\n" * 20)
    print(logo)

    score_1 = ran_1['follower_count']
    score_2 = ran_2['follower_count']
    is_correct = check_answer(ask, score_1, score_2)

    if is_correct:
        score += 1
        print(f"You're right! Current score is {score}")
    else:
        print(f"Sorry that's wrong. Final score is {score}")
        game_should_continue = False
