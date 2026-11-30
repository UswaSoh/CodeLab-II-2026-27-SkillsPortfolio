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
