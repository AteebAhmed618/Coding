import tkinter as tk
import random
from tkinter import messagebox

# Word categories by difficulty
words = {
    "Easy": [
        "cat", "dog", "sun", "pen", "bag", "cup", "map", "fan", "egg", "hat"
    ],
    "Medium": [
        "python", "object", "string", "method", "laptop", "planet", "dragon", "flower", "jungle", "window"
    ],
    "Hard": [
        "hangman", "recursion", "interface", "debugging", "cryptography", "artificial", "algorithm", "functionality", "parameter", "exception"
    ]
}

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.difficulty = tk.StringVar(value="Medium")
        self.reset_game()

    def reset_game(self):
        self.lives = 8
        self.guessed_letters = set()
        self.word = random.choice(words[self.difficulty.get()]).lower()
        self.word_display = ["_" for _ in self.word]

        self.setup_widgets()

    def setup_widgets(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="Select Difficulty:").pack()
        for level in ["Easy", "Medium", "Hard"]:
            tk.Radiobutton(self.root, text=level, variable=self.difficulty, value=level).pack()

        tk.Button(self.root, text="Start Game", command=self.start_game).pack(pady=10)

    def start_game(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.display_label = tk.Label(self.root, text=" ".join(self.word_display), font=("Courier", 24))
        self.display_label.pack(pady=20)

        self.entry = tk.Entry(self.root, font=("Courier", 14))
        self.entry.pack()
        self.entry.focus()

        self.submit_btn = tk.Button(self.root, text="Guess", command=self.make_guess)
        self.submit_btn.pack(pady=10)

        self.status_label = tk.Label(self.root, text=f"Lives: {self.lives}", font=("Arial", 12))
        self.status_label.pack()

    def make_guess(self):
        guess = self.entry.get().strip().lower()
        self.entry.delete(0, tk.END)

        if len(guess) != 1 or not guess.isalpha():
            messagebox.showwarning("Invalid Input", "Please enter a single alphabet letter.")
            return

        if guess in self.guessed_letters:
            messagebox.showinfo("Repeated Guess", f"You already guessed '{guess}'.")
            return

        self.guessed_letters.add(guess)

        if guess in self.word:
            for idx, letter in enumerate(self.word):
                if letter == guess:
                    self.word_display[idx] = guess
        else:
            self.lives -= 1

        self.display_label.config(text=" ".join(self.word_display))
        self.status_label.config(text=f"Lives: {self.lives}")

        if "_" not in self.word_display:
            messagebox.showinfo("Congratulations!", f"You won! The word was: {self.word.upper()}")
            self.ask_replay()
        elif self.lives == 0:
            messagebox.showinfo("Game Over", f"You lost! The word was: {self.word.upper()}")
            self.ask_replay()

    def ask_replay(self):
        if messagebox.askyesno("Play Again?", "Would you like to play again?"):
            self.reset_game()
        else:
            self.root.destroy()

# Run the GUI
root = tk.Tk()
game = HangmanGame(root)
root.mainloop()
