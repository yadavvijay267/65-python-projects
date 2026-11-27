"""Spanish Vocabulary flash cards - mirrors the course Flash Card App, for Spanish.

Tkinter app: a card shows a Spanish word; after 3 seconds it flips to the
English meaning. Tick = you knew it (word is removed from the learning list,
saved to words_to_learn.csv). Cross = see it again later.
If Tkinter/display is unavailable, run:  python main.py --console
"""
import csv
import os
import random
import sys

BACKGROUND_COLOR = "#B1DDC6"
DATA_FILE = os.path.join(os.path.dirname(__file__), "spanish_words.csv")
TO_LEARN_FILE = os.path.join(os.path.dirname(__file__), "words_to_learn.csv")


def load_words():
    path = TO_LEARN_FILE if os.path.exists(TO_LEARN_FILE) else DATA_FILE
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def console_mode():
    words = load_words()
    random.shuffle(words)
    score = 0
    for word in words:
        answer = input(f"Spanish: {word['Spanish']}  -> press Enter to reveal, or 'q' to quit: ")
        if answer.strip().lower() == "q":
            break
        print(f"English: {word['English']}")
        known = input("Did you know it? (y/n): ").strip().lower()
        if known == "y":
            score += 1
    print(f"You knew {score} word(s). Session done.")


def gui_mode():
    import tkinter as tk
    from tkinter import PhotoImage  # noqa: F401  (kept for parity with course app image assets)

    to_learn = load_words()
    current = {}

    window = tk.Tk()
    window.title("Spanish Vocabulary")
    window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

    canvas = tk.Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
    card_title = canvas.create_text(400, 150, text="Spanish", font=("Ariel", 40, "italic"))
    card_word = canvas.create_text(400, 263, text="", font=("Ariel", 60, "bold"))
    canvas.grid(row=0, column=0, columnspan=2)

    def next_card():
        nonlocal current
        if not to_learn:
            canvas.itemconfig(card_title, text="Done")
            canvas.itemconfig(card_word, text="All words learned!")
            return
        current = random.choice(to_learn)
        canvas.itemconfig(card_title, text="Spanish", fill="black")
        canvas.itemconfig(card_word, text=current["Spanish"], fill="black")
        window.after(3000, flip_card)

    def flip_card():
        if current:
            canvas.itemconfig(card_title, text="English", fill="black")
            canvas.itemconfig(card_word, text=current["English"], fill="black")

    def is_known():
        if current in to_learn:
            to_learn.remove(current)
            with open(TO_LEARN_FILE, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["Spanish", "English"])
                writer.writeheader()
                writer.writerows(to_learn)
        next_card()

    right_button = tk.Button(text="Known (tick)", command=is_known, highlightthickness=0)
    right_button.grid(row=1, column=1)
    wrong_button = tk.Button(text="Unknown (cross)", command=next_card, highlightthickness=0)
    wrong_button.grid(row=1, column=0)

    next_card()
    window.mainloop()


if __name__ == "__main__":
    if "--console" in sys.argv:
        console_mode()
    else:
        gui_mode()
