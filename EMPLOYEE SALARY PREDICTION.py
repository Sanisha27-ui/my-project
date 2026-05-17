from tkinter import *
from tkinter import messagebox

# ---------------- FUNCTION ---------------- #

def predict_salary():

    emp_id = entry_id.get().strip()
    name = entry_name.get().strip()
    experience = entry_exp.get().strip()

    # Employee ID Validation
    if not emp_id.isdigit():
        messagebox.showerror(
            "Invalid Employee ID",
            "Employee ID must contain only numbers"
        )
        return

    # Employee Name Validation
    if not name.replace(" ", "").isalpha():
        messagebox.showerror(
            "Invalid Employee Name",
            "Employee Name must contain only alphabets"
        )
        return

    # Experience Validation
    if experience == "":
        messagebox.showerror(
            "Invalid Experience",
            "Please enter experience"
        )
        return

    if experience.startswith("-"):
        messagebox.showerror(
            "Invalid Experience",
            "Experience must be positive numbers only"
        )
        return

    if not experience.isdigit():
        messagebox.showerror(
            "Invalid Experience",
            "Experience must contain only numbers"
        )
        return

    experience = int(experience)

    if experience <= 0:
        messagebox.showerror(
            "Invalid Experience",
            "Experience cannot be 0"
        )
        return

    if experience > 60:
        messagebox.showerror(
            "Invalid Experience",
            "Experience cannot be greater than 60"
        )
        return

    # Salary Logic
    salary = 25000 + (experience * 5000)

    # Experience Level
    if experience < 2:
        level = "Fresher"
    elif experience < 5:
        level = "Intermediate"
    else:
        level = "Experienced"

    # Result Display
    result.config(
        text=f"""Employee ID : {emp_id}
Employee Name : {name}
Experience : {experience} Years
Employee Level : {level}
Predicted Salary : ₹ {salary}"""
    )

# ---------------- WINDOW ---------------- #

root = Tk()
root.title("Employee Salary Prediction")
root.geometry("620x430")
root.config(bg="#020c2b")

# ---------------- HEADER ---------------- #

header = Label(
    root,
    text="EMPLOYEE SALARY PREDICTION SYSTEM",
    bg="#2563eb",
    fg="white",
    font=("Arial", 18, "bold"),
    pady=12
)

header.pack(fill=X)

# ---------------- FRAME ---------------- #

frame = Frame(
    root,
    bg="white",
    padx=20,
    pady=20
)

frame.pack(pady=20)

# Employee ID

Label(
    frame,
    text="Employee ID",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=0, column=0, pady=10, sticky="w")

entry_id = Entry(
    frame,
    font=("Arial", 11),
    width=24
)

entry_id.grid(row=0, column=1, pady=10)

# Employee Name

Label(
    frame,
    text="Employee Name",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=1, column=0, pady=10, sticky="w")

entry_name = Entry(
    frame,
    font=("Arial", 11),
    width=24
)

entry_name.grid(row=1, column=1, pady=10)

# Experience

Label(
    frame,
    text="Experience",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=2, column=0, pady=10, sticky="w")

entry_exp = Entry(
    frame,
    font=("Arial", 11),
    width=24
)

entry_exp.grid(row=2, column=1, pady=10)

# ---------------- BUTTON ---------------- #

Button(
    root,
    text="Predict Salary",
    font=("Arial", 11, "bold"),
    bg="#16a34a",
    fg="white",
    padx=15,
    pady=6,
    command=predict_salary
).pack(pady=8)

# ---------------- RESULT ---------------- #

result = Label(
    root,
    text="Prediction Result",
    font=("Arial", 11, "bold"),
    bg="#020c2b",
    fg="white",
    justify=LEFT
)

result.pack(pady=15)

# ---------------- RUN ---------------- #

root.mainloop()