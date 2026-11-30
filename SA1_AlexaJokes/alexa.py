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
