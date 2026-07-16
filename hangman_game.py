import random
import tkinter as tk
from tkinter import messagebox

class HangmanGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50")  # Elegant dark background

        # Predefined list of 5 words
        self.word_bank = ["python", "developer", "computer", "science", "algorithm"]
        
        # Game state variables
        self.secret_word = ""
        self.guessed_letters = set()
        self.max_incorrect = 6
        self.incorrect_guesses = 0
        
        # UI Setup
        self.create_widgets()
        self.start_new_game()

    def create_widgets(self):
        # Title Label
        self.title_label = tk.Label(
            self.root, text="HANGMAN", font=("Helvetica", 28, "bold"), 
            fg="#ecf0f1", bg="#2c3e50"
        )
        self.title_label.pack(pady=20)

        # Lives Status Label
        self.status_label = tk.Label(
            self.root, text="", font=("Helvetica", 14), 
            fg="#e74c3c", bg="#2c3e50"
        )
        self.status_label.pack(pady=5)

        # Word Display Label (The blanks like _ _ _ _)
        self.word_label = tk.Label(
            self.root, text="", font=("Courier", 32, "bold"), 
            fg="#f1c40f", bg="#2c3e50"
        )
        self.word_label.pack(pady=30)

        # Keyboard Frame (Container for A-Z buttons)
        self.keyboard_frame = tk.Frame(self.root, bg="#2c3e50")
        self.keyboard_frame.pack(pady=10)
        
        # Dictionary to keep track of button objects so we can disable/reset them
        self.buttons = {}
        self.draw_keyboard()

        # Reset Button (Fixed standard tkinter padding option)
        self.reset_button = tk.Button(
            self.root, text="Restart Game", font=("Helvetica", 12, "bold"),
            bg="#27ae60", fg="white", activebackground="#2ecc71", activeforeground="white",
            relief="flat", pady=10, command=self.start_new_game
        )
        self.reset_button.pack(pady=20)

    def draw_keyboard(self):
        # Arrange alphabet into 2 rows for a neat layout
        row1 = "ABCDEFGHIJKLM"
        row2 = "NOPQRSTUVWXYZ"

        # Row 1 Buttons
        for i, letter in enumerate(row1):
            btn = tk.Button(
                self.keyboard_frame, text=letter, font=("Helvetica", 12, "bold"),
                width=3, height=1, bg="#34495e", fg="white", activebackground="#95a5a6",
                relief="groove", command=lambda l=letter: self.handle_guess(l)
            )
            btn.grid(row=0, column=i, padx=3, pady=5)
            self.buttons[letter] = btn

        # Row 2 Buttons
        for i, letter in enumerate(row2):
            btn = tk.Button(
                self.keyboard_frame, text=letter, font=("Helvetica", 12, "bold"),
                width=3, height=1, bg="#34495e", fg="white", activebackground="#95a5a6",
                relief="groove", command=lambda l=letter: self.handle_guess(l)
            )
            btn.grid(row=1, column=i, padx=3, pady=5)
            self.buttons[letter] = btn

    def start_new_game(self):
        # Reset game variables
        self.secret_word = random.choice(self.word_bank).upper()
        self.guessed_letters.clear()
        self.incorrect_guesses = 0
        
        # Reset UI elements
        self.status_label.config(text=f"Hearts remaining: {self.max_incorrect} ❤️")
        self.update_word_display()
        
        # Enable and reset all keyboard buttons
        for letter, btn in self.buttons.items():
            btn.config(state="normal", bg="#34495e", fg="white")

    def update_word_display(self):
        # Build the masked string (e.g., "P _ T H O N")
        displayed = [letter if letter in self.guessed_letters else "_" for letter in self.secret_word]
        self.word_label.config(text=" ".join(displayed))
        return displayed

    def handle_guess(self, letter):
        # Disable the clicked button so it can't be selected again
        self.buttons[letter].config(state="disabled")
        self.guessed_letters.add(letter)

        if letter in self.secret_word:
            # Correct guess: turn button green
            self.buttons[letter].config(bg="#2ecc71")
            current_display = self.update_word_display()
            
            # Check Win Condition
            if "_" not in current_display:
                messagebox.showinfo("Victory!", f"🎉 You saved the hangman!\nThe word was: {self.secret_word}")
                self.disable_all_buttons()
        else:
            # Incorrect guess: turn button red
            self.incorrect_guesses += 1
            self.buttons[letter].config(bg="#e74c3c")
            remaining = self.max_incorrect - self.incorrect_guesses
            self.status_label.config(text=f"Hearts remaining: {remaining} ❤️")
            
            # Check Lose Condition
            if self.incorrect_guesses >= self.max_incorrect:
                messagebox.showerror("Game Over", f"💀 You ran out of guesses!\nThe word was: {self.secret_word}")
                self.disable_all_buttons()

    def disable_all_buttons(self):
        for btn in self.buttons.values():
            btn.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanGUI(root)
    root.mainloop() 