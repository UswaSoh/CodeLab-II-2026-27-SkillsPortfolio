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

# Option 5: Sort student records
def sort_students():
    if not students:
        messagebox.showinfo("No Records", "There are no student records.")
        return
    # Open separate dialog window for sort options
    window = tk.Toplevel(root)
    window.title("Sort Records")
    window.configure(bg=CREAM)
    window.resizable(False, False)

    tk.Label(
        window, text="Sort by:",
        bg=CREAM, fg=DARK
    ).grid(row=0, column=0, padx=12, pady=10)

    sort_choice = ttk.Combobox(
        window,
        values=[
            "Name", "Student Number", "Coursework",
            "Exam Mark", "Percentage"
        ],
        state="readonly"
    )
    sort_choice.current(0)
    sort_choice.grid(row=0, column=1, padx=12, pady=10)

    tk.Label(
        window, text="Order:",
        bg=CREAM, fg=DARK
    ).grid(row=1, column=0, padx=12, pady=10)

    order_choice = ttk.Combobox(
        window,
        values=["Ascending", "Descending"],
        state="readonly"
    )
    order_choice.current(0)
    order_choice.grid(row=1, column=1, padx=12, pady=10)

    def apply_sort():
        choice = sort_choice.get()

        # Sort by chosen field in ascending order first
        if choice == "Name":
            ordered = sorted(
                students, key=lambda s: s.name.lower()
            )
        elif choice == "Student Number":
            ordered = sorted(
                students, key=lambda s: s.code
            )
        elif choice == "Coursework":
            ordered = sorted(
                students, key=lambda s: s.coursework_total()
            )
        elif choice == "Exam Mark":
            ordered = sorted(
                students, key=lambda s: s.exam
            )
        else:
            ordered = sorted(
                students, key=lambda s: s.percentage()
            )

        if order_choice.get() == "Descending":
            ordered.reverse()

        display_students(ordered, "Sorted Student Records")
        window.destroy()

    ttk.Button(
        window,
        text="Sort Records",
        command=apply_sort
    ).grid(row=2, column=0, columnspan=2, pady=12)


# Form used for adding and updating students
def student_form(title, student=None):
    window = tk.Toplevel(root)
    window.title(title)
    window.configure(bg=CREAM)
    window.resizable(False, False)

    labels = [
        "Student Number",
        "Student Name",
        "Coursework 1 (0-20)",
        "Coursework 2 (0-20)",
        "Coursework 3 (0-20)",
        "Exam Mark (0-100)"
    ]

    entries = []

    # Build form labels and text fields in order
    for i, label in enumerate(labels):
        tk.Label(
            window,
            text=label,
            bg=CREAM,
            fg=DARK
        ).grid(row=i, column=0, padx=12, pady=7, sticky="w")

        entry = tk.Entry(window, width=25)
        entry.grid(row=i, column=1, padx=12, pady=7)

        entries.append(entry)

    # Fill in the boxes when updating a student
    if student:
        values = [
            student.code,
            student.name,
            student.marks[0],
            student.marks[1],
            student.marks[2],
            student.exam
        ]

        for entry, value in zip(entries, values):
            entry.insert(0, str(value))

    def save_record():
        code = entries[0].get().strip()
        name = entries[1].get().strip()

        # Check that the basic details are entered correctly
        if not code.isdigit() or name == "" or "," in name:
            messagebox.showwarning(
                "Invalid Details",
                "Enter a valid student number and name."
            )
            return

        # Check that all marks are whole numbers
        try:
            marks = [
                int(entries[i].get())
                for i in range(2, 6)
            ]
        except ValueError:
            messagebox.showwarning(
                "Invalid Marks",
                "Marks must be whole numbers."
            )
            return

        # Check coursework marks
        if not all(0 <= mark <= 20 for mark in marks[:3]):
            messagebox.showwarning(
                "Invalid Marks",
                "Coursework marks must be between 0 and 20."
            )
            return

        # Check exam mark
        if not 0 <= marks[3] <= 100:
            messagebox.showwarning(
                "Invalid Marks",
                "Exam mark must be between 0 and 100."
            )
            return

        # Check for duplicate student numbers
        for s in students:
            if s.code == code and s is not student:
                messagebox.showwarning(
                    "Duplicate Number",
                    "This student number already exists."
                )
                return

        # Update an existing student
        if student:
            student.code = code
            student.name = name
            student.marks = marks[:3]
            student.exam = marks[3]

            message = "Student record updated."

        # Add a new student
        else:
            new_student = Student(
                code, name,
                marks[0], marks[1],
                marks[2], marks[3]
            )

            students.append(new_student)
            message = "Student record added."

        try:
            save_students()
        except OSError:
            messagebox.showerror(
                "Save Error",
                "The student records could not be saved."
            )
            return

        refresh_student_dropdown()
        display_students(students)
        window.destroy()

        messagebox.showinfo("Success", message)

    ttk.Button(
        window,
        text="Save Record",
        command=save_record
    ).grid(row=6, column=0, columnspan=2, pady=12)


# Option 6: Add a student
def add_student():
    student_form("Add Student")


# Option 7: Delete a student
def delete_student():
    student = get_selected_student()

    if student:
        confirm = messagebox.askyesno(
            "Delete Student",
            f"Are you sure you want to delete {student.name}?"
        )

        if confirm:
            students.remove(student)

            try:
                save_students()
            except OSError:
                messagebox.showerror(
                    "Save Error",
                    "The student records could not be saved."
                )
                # Restore removed student if disk write fails
                students.append(student)
                return

            refresh_student_dropdown()
            display_students(students)

            messagebox.showinfo(
                "Deleted",
                "Student record deleted."
            )


# Option 8: Update a student
def update_student():
    student = get_selected_student()

    if student:
        student_form("Update Student", student)


# Display full details when a table row is double-clicked
def show_details(event):
    selected = table.selection()

    if not selected:
        return

    code = selected[0]

    for student in students:
        if student.code == code:
            messagebox.showinfo(
                "Student Details",
                f"Name: {student.name}\n"
                f"Student Number: {student.code}\n\n"
                f"Coursework: {student.coursework_total()} / 60\n"
                f"Exam: {student.exam} / 100\n"
                f"Total: {student.total()} / 160\n"
                f"Percentage: {student.percentage():.1f}%\n"
                f"Grade: {student.grade()}"
            )
            break

