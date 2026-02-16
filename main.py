import random
import tkinter as tk
from tkinter import messagebox

# Step 1: Create main window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")
root.resizable(False, False)

# Step 2: Generate random number
number = random.randint(1, 100)
attempts = 0

# Step 3: Function to check guess
def check_guess():
    global attempts
    try:
        guess = int(entry.get())
        attempts += 1

        if guess < number:
            result_label.config(text="Too Low! Try Again.")
        elif guess > number:
            result_label.config(text="Too High! Try Again.")
        else:
            messagebox.showinfo("Congratulations 🎉",
                                f"You guessed it in {attempts} attempts!")
            reset_game()

    except ValueError:
        result_label.config(text="Please enter a valid number!")

# Step 4: Reset function
def reset_game():
    global number, attempts
    number = random.randint(1, 100)
    attempts = 0
    entry.delete(0, tk.END)
    result_label.config(text="Game restarted! Guess again.")

# Step 5: Create widgets

title_label = tk.Label(root,
                       text="Guess a Number (1-100)",
                       font=("Arial", 14))
title_label.pack(pady=15)

entry = tk.Entry(root, font=("Arial", 14))
entry.pack(pady=5)

submit_button = tk.Button(root,
                          text="Submit Guess",
                          command=check_guess)
submit_button.pack(pady=10)

result_label = tk.Label(root,
                        text="",
                        font=("Arial", 12))
result_label.pack(pady=10)

restart_button = tk.Button(root,
                           text="Restart Game",
                           command=reset_game)
restart_button.pack(pady=5)

# Step 6: Run window
root.mainloop()