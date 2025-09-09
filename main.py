import random
import os
from art import logo  # Make sure you have art.py with a logo variable


def clear_console():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def deal_card():
    """Returns a random card from the deck."""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)


def calculate_score(cards):
    """Calculate the score from a list of cards."""
    if len(cards) == 2 and sum(cards) == 21:
        return 0  # Blackjack

    while 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)


def compare(user_score, computer_score):
    """Compare scores and determine the winner."""
    if user_score == computer_score:
        return "It's a draw 🙃"
    elif computer_score == 0:
        return "Opponent has Blackjack. You lose 😭"
    elif user_score == 0:
        return "Win with a Blackjack! 🎉"
    elif user_score > 21:
        return "You went over. You lose 😤"
    elif computer_score > 21:
        return "Opponent went over. You win 😁"
    elif user_score > computer_score:
        return "You win 😃"
    else:
        return "You lose 😤"


def play_game():
    """Play a game of Blackjack."""
    clear_console()
    print(logo)

    user_cards = []
    computer_cards = []
    game_over = False

    # Deal initial cards
    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"   Your cards: {user_cards}, current score: {user_score}")
        print(f"   Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_over = True
        else:
            another_card = input("Type 'y' to hit, 'n' to stand: ").lower()
            if another_card == 'y':
                user_cards.append(deal_card())
            else:
                game_over = True

    # Computer's turn to draw cards
    while computer_score != 0 and computer_score < 17 and user_score <= 21:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    # Show final results
    print(f"   Your final hand: {user_cards}, final score: {user_score}")
    print(f"   Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))


# Main game loop
while True:
    if input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower() == 'y':
        play_game()
    else:
        print("Thanks for playing!")
        break
