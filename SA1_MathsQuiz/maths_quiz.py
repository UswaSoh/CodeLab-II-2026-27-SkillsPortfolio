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

# Track the quizes progress
score = 0
question_number = 0
attempt = 1
difficulty = ""
num1 = 0
num2 = 0
operation = ""
correct_answer = 0
finished = False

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

# Generate numbers based on difficulty level 
def randomInt(difficulty):
    if difficulty == "Easy":
        return random.randint(0, 9)
    elif difficulty == "Moderate":
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

#  Randomly pick addition or subtraction 
def decideOperation():
    return random.choice(["+", "-"])

# Open quiz screen
def startQuiz(level):
    global difficulty, score, question_number, finished

    difficulty = level
    score = 0
    question_number = 0
    finished = False
    score_label.config(text="Score: 0")
    submit_button.config(state="normal")
    switch_frame(quiz_frame)
    displayProblem()

# Check the user's answer
def submitAnswer():
    global score, attempt, finished

    if finished:
        return

    user_answer = answer_entry.get()

    if not user_answer.isdigit():
        feedback_label.config(text="Please enter a whole number.")
        return

    if int(user_answer) == correct_answer:
        if attempt == 1:
            score += 10
        else:
            score += 5

        score_label.config(text=f"Score: {score}")
        feedback_label.config(text="Correct! Well done.")
        finishQuestion()

    else:
        if attempt == 1:
            attempt = 2
            answer_entry.delete(0, END)
            feedback_label.config(text="Incorrect! Try again.")

        else:
            feedback_label.config(
                text=f"Incorrect! The answer was {correct_answer}."
            )
            finishQuestion()


# Finish the current question
# Finish the current question
def finishQuestion():
    global finished

    finished = True
    answer_entry.config(state="disabled")
    submit_button.config(
        text="Next Question",
        command=displayProblem
    )
    
# This generates the next question
def displayProblem():
    global num1, num2, operation, correct_answer
    global attempt, question_number, finished

    if question_number == 10:
        displayResults()
        return

    question_number += 1
    attempt = 1
    finished = False

    answer_entry.config(state="normal")
    answer_entry.delete(0, END)
    feedback_label.config(text="")
    submit_button.config(text="Submit Answer", command=submitAnswer)

    num1 = randomInt(difficulty)
    num2 = randomInt(difficulty)
    operation = decideOperation()

    if operation == "-" and num2 > num1:
        num1, num2 = num2, num1

    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    question_label.config(text=f"{num1} {operation} {num2}")

# Calculate the final grade
def calculateGrade():
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

# Display final results
def displayResults():
    grade = calculateGrade()
    result_score_label.config(text=f"Your Score: {score}/100")
    result_grade_label.config(text=f"Grade: {grade}")
    switch_frame(result_frame)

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
    command=lambda: startQuiz("Easy")
)
button_easy.pack(pady=8)

button_moderate = Button(
    menu_frame, text="Moderate", width=20, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=lambda: startQuiz("Moderate")
)
button_moderate.pack(pady=8)

button_advanced = Button(
    menu_frame, text="Advanced", width=20, height=2,
    bg=dark_sage, fg="white", font=("Georgia", 12),
    command=lambda: startQuiz("Advanced")
)
button_advanced.pack(pady=8)

# Quiz screen
question_label = Label(
    quiz_frame, text="",
    font=("Georgia", 22, "bold"), bg=bg, fg=brown
)
question_label.pack(pady=50)

# Answer input
answer_entry = Entry(
    quiz_frame, font=("Georgia", 16), justify="center"
)
answer_entry.pack(pady=15)

# Feedback message
feedback_label = Label(
    quiz_frame, text="", font=("Georgia", 12),
    bg=bg, fg=ink
)
feedback_label.pack(pady=10)

# Score display
score_label = Label(
    quiz_frame, text="Score: 0",
    font=("Georgia", 12), bg=bg, fg=dark_sage
)
score_label.pack(pady=10)

# Submit button
submit_button = Button(
    quiz_frame, text="Submit Answer",
    font=("Georgia", 12), bg=sage, fg="white"
)
submit_button.pack(pady=10)
submit_button.config(command=submitAnswer)

home_button = Button(
    quiz_frame, text="Home",
    command=lambda: switch_frame(menu_frame)
)
home_button.pack(pady=10)

# Results screen
result_title = Label(
    result_frame, text="Quiz Completed!",
    font=("Georgia", 25, "bold"), bg=bg, fg=brown
)
result_title.pack(pady=(70, 20))

result_score_label = Label(
    result_frame, text="",
    font=("Georgia", 18), bg=bg, fg=ink
)
result_score_label.pack(pady=15)

result_grade_label = Label(
    result_frame, text="",
    font=("Georgia", 18, "bold"), bg=bg, fg=dark_sage
)
result_grade_label.pack(pady=15)

result_home_button = Button(
    result_frame, text="Return to Menu",
    font=("Georgia", 12), bg=sage, fg="white",
    command=lambda: switch_frame(menu_frame)
)
result_home_button.pack(pady=25)

menu_frame.pack(fill="both", expand=True)

root.mainloop()