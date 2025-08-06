import tkinter as tk
from tkinter import messagebox
import random
import winsound  # For Windows sound effects (use `playsound` for cross-platform)

class GuessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎲 Number Guessing Game")
        self.root.geometry("420x420")
        self.root.configure(bg="#f0f8ff")

        self.difficulty = tk.StringVar(value="Easy")
        self.secret_number = 0
        self.attempts = 0
        self.range_end = 10  # Default for Easy

        self.build_ui()
        self.set_difficulty()

    def build_ui(self):
        tk.Label(self.root, text="Guess the Number!", font=("Comic Sans MS", 20, "bold"), bg="#f0f8ff").pack(pady=10)

        tk.Label(self.root, text="Choose Difficulty:", font=("Arial", 12), bg="#f0f8ff").pack()
        difficulties = ["Easy", "Medium", "Hard"]
        self.diff_menu = tk.OptionMenu(self.root, self.difficulty, *difficulties, command=self.set_difficulty)
        self.diff_menu.config(font=("Arial", 10))
        self.diff_menu.pack()

        self.instructions = tk.Label(self.root, text="", font=("Arial", 12), bg="#f0f8ff")
        self.instructions.pack(pady=5)

        self.entry = tk.Entry(self.root, font=("Arial", 14), justify='center')
        self.entry.pack(pady=10)

        tk.Button(self.root, text="🎯 Submit Guess", font=("Arial", 12), bg="#4CAF50", fg="white", command=self.check_guess).pack(pady=5)

        self.result = tk.Label(self.root, text="", font=("Arial", 14), bg="#f0f8ff", fg="blue")
        self.result.pack(pady=10)

        self.attempt_label = tk.Label(self.root, text="Attempts: 0", font=("Arial", 12), bg="#f0f8ff")
        self.attempt_label.pack()

        tk.Button(self.root, text="🔄 Restart Game", font=("Arial", 10), bg="#f44336", fg="white", command=self.restart_game).pack(pady=10)

        self.emoji_label = tk.Label(self.root, text="", font=("Arial", 25), bg="#f0f8ff")
        self.emoji_label.pack(pady=5)

    def set_difficulty(self, *args):
        level = self.difficulty.get()
        if level == "Easy":
            self.range_end = 10
        elif level == "Medium":
            self.range_end = 50
        else:
            self.range_end = 100

        self.secret_number = random.randint(1, self.range_end)
        self.attempts = 0
        self.attempt_label.config(text="Attempts: 0")
        self.result.config(text="")
        self.emoji_label.config(text="")
        self.entry.delete(0, tk.END)
        self.instructions.config(text=f"I'm thinking of a number between 1 and {self.range_end} 🤔")
        self.play_sound("restart")

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1
            self.attempt_label.config(text=f"Attempts: {self.attempts}")

            if guess < self.secret_number:
                self.result.config(text="Too low! 🔻 Try again.")
                self.emoji_label.config(text="😅")
                self.play_sound("wrong")
            elif guess > self.secret_number:
                self.result.config(text="Too high! 🔺 Try again.")
                self.emoji_label.config(text="🤔")
                self.play_sound("wrong")
            else:
                self.result.config(text=f" Correct! It was {self.secret_number}")
                self.emoji_label.config(text="🎊🥳🎊")
                self.play_sound("correct")
                messagebox.showinfo("Well Done!", f"You guessed the number in {self.attempts} attempts!")
        except ValueError:
            self.result.config(text="❗ Enter a valid number!")
            self.emoji_label.config(text="❌")

    def restart_game(self):
        self.set_difficulty()

    def play_sound(self, event):
        try:
            if event == "correct":
                winsound.MessageBeep(winsound.MB_OK)
            elif event == "wrong":
                winsound.Beep(500, 150)
            elif event == "restart":
                winsound.Beep(300, 100)
        except:
            pass  # Fail silently if sound fails

# Start Game
root = tk.Tk()
game = GuessGame(root)
root.mainloop()
