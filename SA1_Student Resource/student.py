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
# Load student records from the file
def load_students():
    student_list = []
    with open(file_path, "r") as file:
        lines = file.readlines()
    # Skip first line since it holds record count
    for line in lines[1:]:
        data = line.strip().split(",")
        if len(data) == 6:
            try:
                student = Student(
                    data[0], data[1],
                    int(data[2]), int(data[3]),
                    int(data[4]), int(data[5])
                )
                student_list.append(student)
            except ValueError:
                continue
    return student_list

# Save student records to the file
def save_students():
    with open(file_path, "w") as file:
        file.write(str(len(students)) + "\n")
        for s in students:
            file.write(
                f"{s.code},{s.name},{s.marks[0]},"
                f"{s.marks[1]},{s.marks[2]},{s.exam}\n"
            )

# Refresh the student drop-down
def refresh_student_dropdown():
    student_options = [
        f"{s.name} — {s.code}"
        for s in students
    ]

    student_dropdown["values"] = student_options
    student_dropdown.set("")

# Find the student selected in the drop-down
def get_selected_student():
    selected = student_dropdown.get()
    if selected == "":
        messagebox.showwarning(
            "Select Student",
            "Please select a student from the drop-down."
        )
        return None
    # Extract student code from display label
    code = selected.split(" — ")[-1]
    for s in students:
        if s.code == code:
            return s
    messagebox.showinfo("Not Found", "Student not found.")
    return None

# Display records in the table
def display_students(records, heading="All Student Records"):
    title_label.config(text=heading)
    # Clear old rows before inserting new ones
    table.delete(*table.get_children())
    for s in records:
        table.insert("", tk.END, iid=s.code, values=(
            s.name,
            s.code,
            f"{s.coursework_total()} / 60",
            f"{s.exam} / 100",
            f"{s.percentage():.1f}%",
            s.grade()
        ))
    if students:
        average = sum(s.percentage() for s in students) / len(students)
    else:
        average = 0
    summary_label.config(
        text=f"Class size: {len(students)}     |     "
             f"Average percentage: {average:.1f}%"
    )


# Option 1: View all students
def view_all():
    display_students(students)

# Option 2: View an individual student
def view_individual():
    student = get_selected_student()
    if student:
        display_students([student], "Individual Student Record")

# Option 3: Show the highest total score
def show_highest():
    if not students:
        messagebox.showinfo("No Records", "There are no student records.")
        return
    highest = max(s.total() for s in students)
    # Keep ties if multiple students share top score
    results = [
        s for s in students
        if s.total() == highest
    ]
    display_students(results, "Highest Total Score")

# Option 4: Show the lowest total score
def show_lowest():
    if not students:
        messagebox.showinfo("No Records", "There are no student records.")
        return
    lowest = min(s.total() for s in students)
    # Keep ties if multiple students share lowest score
    results = [
        s for s in students
        if s.total() == lowest
    ]
    display_students(results, "Lowest Total Score")
