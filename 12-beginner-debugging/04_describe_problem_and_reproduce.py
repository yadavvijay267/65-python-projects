"""Debugging exercise 4: Describe the problem / reproduce the bug.

Two small course examples about understanding a bug before fixing it.

Example A - unreachable code:
    def my_function():
        for i in range(1, 20):
            if i == 20:
                print("You got it")
    The loop is range(1, 20), which stops at 19, so i is never 20 and
    nothing ever prints. Fix: range(1, 21).

Example B - mutation / randomness bug:
    import random
    dice_imgs = ["1", "2", "3", "4", "5", "6"]
    dice_num = random.randint(1, 6)
    print(dice_imgs[dice_num])
    randint(1, 6) can return 6, but valid indexes are 0-5, so this
    sometimes crashes with IndexError. Fix: random.randint(0, 5),
    or dice_imgs[dice_num - 1].
"""
import random


def my_function():
    """Fixed version: range(1, 21) so 20 is actually reached."""
    messages = []
    for i in range(1, 21):  # FIX: was range(1, 20)
        if i == 20:
            messages.append("You got it")
    return messages


def roll_dice():
    """Fixed version: index 0-5 only."""
    dice_imgs = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
    dice_num = random.randint(0, 5)  # FIX: was randint(1, 6) used as index
    return dice_imgs[dice_num]


if __name__ == "__main__":
    print(my_function())
    print("You rolled:", roll_dice())
    assert my_function() == ["You got it"]
    for _ in range(100):
        assert roll_dice() in ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
    print("Self-checks passed.")
