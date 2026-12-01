# SA_1 Maths Quiz by Uswa Sohail 
# This is the Ai Acknowledgement:  OpenAI ChatGPT used in certain areas of this code for help
from tkinter import *
from tkinter import messagebox# used for the pop up message
import random # used to generate our random numbers
from PIL import Image, ImageTk
from pathlib import Path
root = Tk()
root.iconbitmap("SA1_MathsQuiz/math.ico")# the file logo- its a calculator
root.title("Maths Quiz: SA 1")
root.geometry("500x500")
root.config(bg="#F3EBDD")
root.resizable(False, False)


# Warm earthy palette for the elements
bg = "#F3EBDD" # wanted the code to have a calm bg so it does not get too overwhelming
panel = "#E5D8C3"
sage = "#78866B"
dark_sage = "#4B5945"
ink = "#39352E"
brown = "#695642"

# Track the quizes progress throughout 
score = 0
question_number = 0
attempt = 1
difficulty = ""
num1 = 0
num2 = 0
operation = ""
correct_answer = 0
finished = False

# Seperate frames for each screen 
menu_frame = Frame(root, bg=bg)
quiz_frame = Frame(root, bg=bg)
result_frame = Frame(root, bg=bg)

# Homepage background image
image_path = Path(__file__).parent / "maths_background.jpg"

background_image = Image.open(image_path)
background_image = background_image.resize((500, 500))
background_photo = ImageTk.PhotoImage(background_image)

background_label = Label(menu_frame, image=background_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)
background_label.lower()

#Quiz background image
quiz_image = Image.open(Path(__file__).parent / "math_background.jpg")
quiz_image = quiz_image.resize((500, 500))
quiz_photo = ImageTk.PhotoImage(quiz_image)

quiz_background_label = Label(quiz_frame, image=quiz_photo)
quiz_background_label.place(x=0, y=0, relwidth=1, relheight=1)
quiz_background_label.lower()

# Switching between screens
def switch_frame(frame):
    menu_frame.pack_forget()
    quiz_frame.pack_forget()
    result_frame.pack_forget()
    frame.pack(fill="both", expand=True)

# Reset counters and show main menu (goes back to homepage)
def displayMenu():
    global score, question_number, finished
    score = 0
    question_number = 0
    finished = False
    score_label.config(text="Score: 0")
    switch_frame(menu_frame)

# Confirm before leaving an active quiz this is where the pop up message is used
def goHome():
    answer = messagebox.askyesno(
        "Return to Menu",
        "Are you sure you want to leave this quiz?"
    )
    if answer:
        displayMenu()

# Generate numbers based on difficulty level- where random numbers is used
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

# Compare the user's answer with the correct answer
def isCorrect(user_answer, correct_answer):
    return user_answer == correct_answer

# This generates the next question once the button is pressed 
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
    # Swap operations to avoid negative differences(this is to avoid overcomplicating the answers)
    if operation == "-" and num2 > num1:
        num1, num2 = num2, num1

    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    question_label.config(text=f"{num1} {operation} {num2} = ?")
    progress_label.config(text=f"Question {question_number} / 10")
    score_label.config(text=f"Score: {score}")
    answer_entry.focus()
    submit_button.config(text="Submit")

# Check the user's answer (used to cross check and then decide whether to proceed forward with it or to give another chance)
def submitAnswer():
    global score, attempt, finished

    if finished:
        if question_number == 10:
            displayResults()
        else:
            displayProblem()
        return
    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        feedback_label.config(text="Please enter a whole number.")
        return

    if isCorrect(user_answer, correct_answer):
        if attempt == 1:
            score += 10
        else:
            score += 5

        feedback_label.config(text="Correct! Well done.")
        finishQuestion()

    elif attempt == 1:
        attempt = 2
        feedback_label.config(text="Not quite! Try again.")
        answer_entry.delete(0, END)
        answer_entry.focus()

    else:
        feedback_label.config(
            text=f"The correct answer was {correct_answer}."
        )
        finishQuestion()

# Lock input and update button label for next step
def finishQuestion():
    global finished

    finished = True
    answer_entry.config(state="disabled")
    score_label.config(text=f"Score: {score}")

    if question_number == 10:
        submit_button.config(text="See Results")
    else:
        submit_button.config(text="Next Question")

# Calculate the final grade(just for the results page)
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

# Display final results and completion message
def displayResults():
    grade = calculateGrade()
    result_score_label.config(text=f"Your Score: {score}/100")
    result_grade_label.config(text=f"Grade: {grade}")

    messagebox.showinfo(
        "Quiz Complete!",
        f"You finished the quiz!\n\nYour score: {score}/100\nYour grade: {grade}"
    )

    switch_frame(result_frame)

# Initialize new 10-question session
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

#--------- Menu screen ----------
#Designing the User Interface and deciding which fonts to match the theme
title_label = Label(
    menu_frame, text="Maths Quiz",
    font=("Georgia", 25, "bold"), bg=bg, fg=brown
)
title_label.pack(pady=(55, 10))
# the Intro to the Quizz!!
intro_label = Label(
    menu_frame, text="Hope you have fun solving this quiz!",
    font=("Georgia", 12, "italic"), bg=bg, fg=ink
)
intro_label.pack(pady=5)
#This is just for the extra readibility
mode_label = Label(
    menu_frame, text="Select your difficulty level",
    font=("Georgia", 15), bg=bg, fg=ink
)
mode_label.pack(pady=25)

# Difficulty selector buttons
#EASY MODEEE
button_easy = Button(
    menu_frame, text="Easy (Single Digit)", width=20, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=lambda: startQuiz("Easy")
)
button_easy.pack(pady=8)
#MODERATE MODEE
button_moderate = Button(
    menu_frame, text="Moderate (Double Digit)", width=20, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=lambda: startQuiz("Moderate")
)
button_moderate.pack(pady=8)
#ADVANCE MODE
button_advanced = Button(
    menu_frame, text="Advanced (Four Digit)", width=20, height=2,
    bg=dark_sage, fg="white", font=("Georgia", 12),
    command=lambda: startQuiz("Advanced")
)
button_advanced.pack(pady=8)

# ------Quiz screen-------
# Question progress
progress_label = Label(
    quiz_frame, text="", font=("Georgia", 13),
    bg=bg, fg=brown
)
progress_label.pack(pady=(25, 5))
#score display- following the same typography here as well
score_label = Label(
    quiz_frame, text="Score: 0",
    font=("Georgia", 13),
    bg=bg, fg=brown
)
score_label.pack(pady=(5, 15))
# Question Label
question_label = Label(
    quiz_frame, text="",
    font=("Georgia", 25, "bold"),
    bg=panel, fg=ink, width=20, pady=25
)
question_label.pack(pady=15)

# Numeric answer input field
answer_entry = Entry(
    quiz_frame, font=("Georgia", 16), justify="center"
)
answer_entry.pack(pady=(5, 15))

# Feedback message
feedback_label = Label(
    quiz_frame, text="", font=("Georgia", 12),
    bg=bg, fg=ink
)
feedback_label.pack(pady=5)

# Submit button
submit_button = Button(
    quiz_frame, text="Submit", width=18, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=submitAnswer
)
submit_button.pack(pady=(0, 15))
#home Button
home_button = Button(
    quiz_frame, text="Home", width=12,
    bg=panel, fg=ink, font=("Georgia", 11),
    command=goHome
)
home_button.pack(pady=10)

# ----Results screen------
result_title = Label(
    result_frame, text="Quiz Completed!",
    font=("Georgia", 25, "bold"), bg=bg, fg=brown
)
result_title.pack(pady=(70, 20))

result_score_label = Label(
    result_frame, text="",
    font=("Georgia", 18),
    bg=panel, fg=ink, pady=20, width=20
)
result_score_label.pack(pady=15)

result_grade_label = Label(
    result_frame, text="",
    font=("Georgia", 20, "bold"),
    bg=bg, fg=dark_sage
)
result_grade_label.pack(pady=15)

play_again_button = Button(
    result_frame, text="Play Again", width=18, height=2,
    bg=sage, fg="white", font=("Georgia", 12),
    command=displayMenu
)
play_again_button.pack(pady=10)

result_home_button = Button(
    result_frame, text="Home", width=18, height=2,
    bg=panel, fg=ink, font=("Georgia", 12),
    command=displayMenu
)
result_home_button.pack(pady=5)

menu_frame.pack(fill="both", expand=True)
root.mainloop()