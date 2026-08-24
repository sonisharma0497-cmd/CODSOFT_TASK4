import tkinter as tk
import random

# Create window
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("400x400")

choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(
        text=f"You: {user_choice}\nComputer: {computer_choice}\n\n{result}"
    )

# Heading
title = tk.Label(window, text="Rock Paper Scissors", font=("Arial", 20, "bold"))
title.pack(pady=20)

# Buttons
rock_button = tk.Button(window, text="Rock", width=15,
                        command=lambda: play("Rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(window, text="Paper", width=15,
                         command=lambda: play("Paper"))
paper_button.pack(pady=5)

scissors_button = tk.Button(window, text="Scissors", width=15,
                            command=lambda: play("Scissors"))
scissors_button.pack(pady=5)

# Result
result_label = tk.Label(window, text="Choose one!", font=("Arial", 14))
result_label.pack(pady=30)

# Run program
window.mainloop()

