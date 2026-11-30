import tkinter as tk
import random #used to look through all of the jokes in our text file
from pathlib import Path
from PIL import Image, ImageTk
# Set up main window and lock size- so that the images dont change as well 
root = tk.Tk()
root.title("Minion Joke Machine")
root.geometry("600x750")
root.resizable(False, False)

# the colour scheme for assessment 
butter = "#FFF2B0"
dark_blue = "#233B63"
blue = "#426A9A"
ink = "#252525"

# Create full size canvas without border
canvas = tk.Canvas(root, width=600, height=750, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Resolve asset path relative to script
image_path = Path(__file__).parent / "minion.png"

# Load background image for Tkinter canvas
background_image = Image.open(image_path)
background_photo = ImageTk.PhotoImage(background_image)

# Draw image anchored at top left
canvas.create_image(0, 0, anchor="nw", image=background_photo)
# Store loaded jokes and session flags
jokes = []
current_punchline = ""
joke_started = False

file_path = Path(__file__).parent / "randomJokes.txt"

# Parse question and punchline pairs from file
try:
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if "?" in line:
                setup, punchline = line.split("?", 1)

                # Trim leading dashes and extra spaces
                setup = setup.lstrip("- ").strip()
                punchline = punchline.strip()

                jokes.append((setup + "?", punchline))

except FileNotFoundError:
    print("randomJokes.txt could not be found.")

# Pick random joke and reset punchline display
def loadJoke():
    global current_punchline

    if not jokes:
        setup_label.config(text="No jokes could be loaded.")
        return

    setup, current_punchline = random.choice(jokes)

    setup_label.config(text=setup)
    punchline_label.config(text="")

# Start first joke and toggle button states
def startQuiz():
    global joke_started

    if not joke_started:
        joke_started = True
        loadJoke()

        start_button.config(state="disabled")
        next_button.config(state="normal")

# Load another joke once session started
def nextJoke():
    if joke_started:
        loadJoke()

# Reveal punchline for current joke
def showPunchline():
    if current_punchline:
        punchline_label.config(text=current_punchline)

# Close window and exit app
def quitApp():
    root.destroy()
# Draw smooth rounded rectangle on canvas
def roundedRect(x1, y1, x2, y2, radius, fill):
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1
    ]

    canvas.create_polygon(
        points,
        smooth=True,
        fill=fill,
        outline=dark_blue,
        width=4
    )

# Place header label over canvas
title_label = tk.Label(
    root,
    text="THE MINION MACHINE",
    font=("Arial", 18, "bold"),
    bg=butter,
    fg=dark_blue,
    padx=10,
    pady=5
)

canvas.create_window(300, 130, window=title_label)

# Flat start button over canvas
start_button = tk.Button(
    root,
    text="Alexa, Tell Me a Joke!",
    command=startQuiz,
    font=("Arial", 12, "bold"),
    bg=blue,
    fg="white",
    activebackground=dark_blue,
    activeforeground="white",
    relief="flat",
    bd=0,
    highlightthickness=0,
    padx=18,
    pady=9
)

canvas.create_window(300, 180, window=start_button)

# Button to reveal punchline text
punchline_button = tk.Button(
    root,
    text="Show Punchline",
    command=showPunchline,
    font=("Arial", 12, "bold"),
    bg=dark_blue,
    fg="white",
    activebackground=blue,
    activeforeground="white",
    relief="flat",
    bd=0,
    highlightthickness=0,
    padx=15,
    pady=8
)

canvas.create_window(210, 515, window=punchline_button)

# Draw card background behind joke labels
roundedRect(65, 215, 535, 470, 40, butter)

# Wrapped setup text label
setup_label = tk.Label(
    root,
    text="Press Alexa to start!",
    font=("Arial", 16, "bold"),
    bg=butter,
    fg=dark_blue,
    wraplength=390,
    justify="center"
)

canvas.create_window(300, 300, window=setup_label)

# Wrapped punchline text label
punchline_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg=butter,
    fg=ink,
    wraplength=390,
    justify="center"
)

canvas.create_window(300, 380, window=punchline_label)

# Disabled until quiz starts
next_button = tk.Button(
    root,
    text="Next Question",
    command=nextJoke,
    font=("Arial", 12, "bold"),
    bg=blue,
    fg="white",
    activebackground=dark_blue,
    activeforeground="white",
    relief="flat",
    bd=0,
    highlightthickness=0,
    padx=15,
    pady=8,
    state="disabled"
)

canvas.create_window(390, 515, window=next_button)

# Exit button at bottom center
quit_button = tk.Button(
    root,
    text="Quit",
    command=quitApp,
    font=("Arial", 12, "bold"),
    bg="#555555",
    fg="white",
    activebackground="#333333",
    activeforeground="white",
    relief="flat",
    bd=0,
    highlightthickness=0,
    padx=20,
    pady=8
)

canvas.create_window(300, 585, window=quit_button)

# Start Tkinter event loop
root.mainloop()