"""The Secret Auction Program - a blind auction.

Each bidder enters their name and bid in secret. After each bid the
screen is cleared so the next bidder cannot see previous bids.
At the end the highest bidder wins.
"""
import os

from art import logo


def clear():
    """Clear the console screen (Windows and POSIX)."""
    os.system("cls" if os.name == "nt" else "clear")


def find_highest_bidder(bidding_record):
    """Print the winner from a {name: bid} dictionary."""
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")


def main():
    print(logo)
    bids = {}
    bidding_finished = False

    while not bidding_finished:
        name = input("What is your name?: ")
        price = int(input("What is your bid?: $"))
        bids[name] = price

        should_continue = input(
            "Are there any other bidders? Type 'yes' or 'no'.\n"
        ).lower()
        if should_continue == "no":
            bidding_finished = True
            find_highest_bidder(bids)
        elif should_continue == "yes":
            clear()


if __name__ == "__main__":
    main()
