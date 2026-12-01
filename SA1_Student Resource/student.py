import tkinter as tk
from tkinter import ttk, messagebox # this for the pop- up messages
from pathlib import Path 
# Colours the entire visual theme is based on these
GREEN = "#263D32"
OLIVE = "#687653"
BEIGE = "#E9E1D0"
CREAM = "#F5F1E8"
BROWN = "#795B43"
DARK = "#39372F"
# File location
file_path = Path(__file__).parent / "studentMarks.txt"

# Student class- main class and functions
class Student:
    def __init__(self, code, name, mark1, mark2, mark3, exam):
        self.code = code
        self.name = name
        # Store three coursework marks in a list
        self.marks = [mark1, mark2, mark3]
        self.exam = exam
    def coursework_total(self):
        return sum(self.marks)
    def total(self):
        return self.coursework_total() + self.exam
    # Total marks are out of 160
    def percentage(self):
        return self.total() / 160 * 100
    def grade(self):
        percent = self.percentage()
        if percent >= 70:
            return "A"
        elif percent >= 60:
            return "B"
        elif percent >= 50:
            return "C"
        elif percent >= 40:
            return "D"
        else:
            return "F"