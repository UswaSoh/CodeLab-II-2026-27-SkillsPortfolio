from tkinter import *
from tkinter import messagebox
import random
root = Tk()
root.title("Maths Quiz: SA 1")
root.geometry("500x500")
root.config(bg="#F3EBDD")
root.resizable(False, False)

# Warm earthy palette for the elements
bg = "#F3EBDD"
panel = "#E5D8C3"
sage = "#78866B"
dark_sage = "#4B5945"
ink = "#39352E"
brown = "#695642"

# Track quiz progress
score = 0
question_number = 0
attempt = 1
difficulty = ""

# Create frames for different screens
menu_frame = Frame(root, bg=bg)
quiz_frame = Frame(root, bg=bg)
result_frame = Frame(root, bg=bg)

# Switch between screens
def switch_frame(frame):
    menu_frame.pack_forget()
    quiz_frame.pack_forget()
    result_frame.pack_forget()

    frame.pack(fill="both", expand=True)

# Open quiz screen
def startQuiz():
    switch_frame(quiz_frame)

# Menu screen
title_label = Label(
    menu_frame, text="Maths Quiz",
    font=("Georgia", 25, "bold"), bg=bg, fg=brown
)
title_label.pack(pady=(55, 10))

intro_label = Label(
    menu_frame, text="Hope you have fun solving this quiz!",
    font=("Georgia", 12, "italic"), bg=bg, fg=ink
)
intro_label.pack(pady=5)

mode_label = Label(
    menu_frame, text="Select your difficulty level",
    font=("Georgia", 15), bg=bg, fg=ink
)
mode_label.pack(pady=25)

# Difficulty selector buttons
button_easy = Button(
    menu_frame, text="Easy", width=20, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=startQuiz
)
button_easy.pack(pady=8)

button_moderate = Button(
    menu_frame, text="Moderate", width=20, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=startQuiz
)
button_moderate.pack(pady=8)

button_advanced = Button(
    menu_frame, text="Advanced", width=20, height=2,
    bg=dark_sage, fg="white", font=("Georgia", 12),
    command=startQuiz,
)
button_advanced.pack(pady=8)

# Temporary quiz screen
quiz_title = Label(
    quiz_frame, text="Quiz Screen",
    font=("Georgia", 24), bg=bg, fg=brown
)
quiz_title.pack(pady=50)

home_button = Button(
    quiz_frame, text="Home",
    command=lambda: switch_frame(menu_frame)
)
home_button.pack(pady=10)

# Open quiz screen
def startQuiz():
    switch_frame(quiz_frame)


menu_frame.pack(fill="both", expand=True)

root.mainloop()