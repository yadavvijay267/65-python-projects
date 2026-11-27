"""Type Flow — Tkinter typing speed test with live WPM and accuracy."""
import tkinter as tk
import random
import time

SAMPLE_TEXTS = [
    "the quick brown fox jumps over the lazy dog",
    "practice makes perfect when you type every single day",
    "python is a powerful language for building useful programs",
    "focus on accuracy first and speed will follow naturally",
    "a journey of a thousand miles begins with a single step",
]


class TypeFlowApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Type Flow — Typing Speed Test")
        self.root.geometry("720x420")
        self.start_time = None
        self.target = random.choice(SAMPLE_TEXTS)
        tk.Label(root, text="Type Flow", font=("Arial", 18, "bold")).pack(pady=8)
        self.sample_label = tk.Label(root, text=self.target, font=("Consolas", 14),
                                     wraplength=640, fg="#333")
        self.sample_label.pack(pady=10)
        self.entry = tk.Text(root, height=4, width=70, font=("Consolas", 13))
        self.entry.pack(pady=8)
        self.entry.bind("<KeyRelease>", self.on_type)
        self.stats = tk.Label(root, text="WPM: 0   Accuracy: 100%   Time: 0.0s",
                              font=("Arial", 13))
        self.stats.pack(pady=8)
        tk.Button(root, text="Reset / New Text", command=self.reset).pack(pady=5)
        self.status = tk.Label(root, text="Start typing to begin the timer.")
        self.status.pack()

    def on_type(self, event=None):
        typed = self.entry.get("1.0", "end-1c")
        if typed and self.start_time is None:
            self.start_time = time.time()
        if self.start_time is None:
            return
        elapsed = max(time.time() - self.start_time, 0.01)
        correct = sum(1 for a, b in zip(typed, self.target) if a == b)
        accuracy = (correct / len(typed) * 100) if typed else 100.0
        wpm = (correct / 5) / (elapsed / 60)
        self.stats.config(text=f"WPM: {wpm:.0f}   Accuracy: {accuracy:.0f}%   Time: {elapsed:.1f}s")
        if typed == self.target:
            self.status.config(text=f"Finished! Final WPM: {wpm:.0f}, Accuracy: {accuracy:.0f}%")

    def reset(self):
        self.start_time = None
        self.target = random.choice(SAMPLE_TEXTS)
        self.sample_label.config(text=self.target)
        self.entry.delete("1.0", tk.END)
        self.stats.config(text="WPM: 0   Accuracy: 100%   Time: 0.0s")
        self.status.config(text="Start typing to begin the timer.")


def main():
    root = tk.Tk()
    TypeFlowApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
