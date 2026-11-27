"""Blackjack Game - 100 Days of Code (Day 11 capstone).

Rules (course version):
- The deck is unlimited in size.
- There are no jokers.
- The Jack / Queen / King all count as 10.
- The Ace can count as 11 or 1.
- Cards list: [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
- The cards in the list have equal probability of being drawn.
- Cards are not removed from the deck as they are drawn.
- The computer is the dealer.
- The dealer must keep drawing while their score is under 17.
- A hand with a score of 0 is a Blackjack (an Ace + a 10-value card).
"""

import random
import os
from art import logo


def deal_card():
    """Return a random card from the deck."""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)


def calculate_score(cards):
    """Take a list of cards and return the score calculated from the cards.

    Returns 0 for a Blackjack (two cards: Ace + 10). Converts an Ace
    from 11 to 1 when the hand would otherwise go over 21.
    """
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)


def compare(user_score, computer_score):
    """Compare final scores and return the result message."""
    if user_score > 21 and computer_score > 21:
        return "You went over. You lose \U0001f923"
    if user_score == computer_score:
        return "Draw \U0001f643"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack \U0001f624"
    elif user_score == 0:
        return "Win with a Blackjack \U0001f60e"
    elif user_score > 21:
        return "You went over. You lose \U0001f622"
    elif computer_score > 21:
        return "Opponent went over. You win \U0001f60a"
    elif user_score > computer_score:
        return "You win \U0001f60a"
    else:
        return "You lose \U0001f622"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def play_game():
    print(logo)
    user_cards = []
    computer_cards = []
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"   Your cards: {user_cards}, current score: {user_score}")
        print(f"   Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    # Once the user is done, let the dealer play: draw while under 17.
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"   Your final hand: {user_cards}, final score: {user_score}")
    print(f"   Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))


while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower() == "y":
    clear()
    play_game()
