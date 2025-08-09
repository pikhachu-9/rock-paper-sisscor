import tkinter as tk
import random


root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("300x200")

def play(choice):
    computer = random.choice(["Rock", "Paper", "Scissors"])
    if choice == computer:
        label.config(text="Draw!")
    elif (choice == "Rock" and computer == "Scissors") or \
         (choice == "Paper" and computer == "Rock") or \
         (choice == "Scissors" and computer == "Paper"):
        label.config(text="You win!")
    else:
        label.config(text="You lose!")

label = tk.Label(root, text="Choose Rock, Paper, or Scissors")
label.pack(pady=10)

tk.Button(root, text="Rock", command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", command=lambda: play("Scissors")).pack(pady=5)

root.mainloop()
