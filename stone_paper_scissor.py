import tkinter as tk
from tkinter import messagebox
import random

class RPSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stone Paper Scissor Game")
        self.root.geometry("400x400")
        self.root.resizable(False, False)

        # Game variables
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0

        # Title
        title = tk.Label(root, text="🪨 STONE  📄 PAPER  ✂ SCISSOR", font=("Arial", 16, "bold"))
        title.pack(pady=10)

        # Result display
        self.result_label = tk.Label(root, text="Make your move!", font=("Arial", 12),
                                     relief="sunken", width=40, height=3)
        self.result_label.pack(pady=10)

        # Choice buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Stone", width=10, command=lambda: self.play_round("Stone")).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Paper", width=10, command=lambda: self.play_round("Paper")).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Scissor", width=10, command=lambda: self.play_round("Scissor")).grid(row=0, column=2, padx=5)

        # Scoreboard
        self.score_label = tk.Label(root, text=self.get_score_text(), font=("Arial", 11, "bold"))
        self.score_label.pack(pady=15)

        # Controls
        control_frame = tk.Frame(root)
        control_frame.pack()

        tk.Button(control_frame, text="Reset Game", command=self.reset_scores).grid(row=0, column=0, padx=10)
        tk.Button(control_frame, text="About", command=self.show_about).grid(row=0, column=1, padx=10)

    def get_score_text(self):
        return f"Player: {self.player_score}   Computer: {self.computer_score}   Rounds: {self.rounds_played}"

    def play_round(self, player_choice):
        comp_choice = random.choice(["Stone", "Paper", "Scissor"])
        self.rounds_played += 1

        if player_choice == comp_choice:
            result = "It's a Tie!"
        elif (player_choice == "Stone" and comp_choice == "Scissor") or \
             (player_choice == "Scissor" and comp_choice == "Paper") or \
             (player_choice == "Paper" and comp_choice == "Stone"):
            result = "You Win!"
            self.player_score += 1
        else:
            result = "You Lose!"
            self.computer_score += 1

        self.result_label.config(
            text=f"You chose {player_choice}\nComputer chose {comp_choice}\n{result}"
        )
        self.score_label.config(text=self.get_score_text())

    def reset_scores(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.result_label.config(text="Make your move!")
        self.score_label.config(text=self.get_score_text())

    def show_about(self):
        messagebox.showinfo("About", "Stone Paper Scissor Game\nMade using Python and Tkinter")

# ---- Run Game ----
if __name__ == "__main__":
    root = tk.Tk()
    app = RPSApp(root)
    root.mainloop()