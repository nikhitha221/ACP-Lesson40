from tkinter import *
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        name = name_entry.get().strip()
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        today = date.today()

      
        age = today.year - year
        if (today.month, today.day) < (month, day):
            age -= 1

        result_label.config(
            text=f"Hello {name}! You are {age} years old.",
            fg="#006400"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric values for date, month, and year."
        )


root = Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.configure(bg="#E6F2FF")

heading = Label(
    root,
    text="Age Calculator App",
    font=("Arial", 16, "bold"),
    bg="#E6F2FF",
    fg="#003366"
)
heading.pack(pady=15)

frame = Frame(root, bg="#E6F2FF")
frame.pack(pady=10)

Label(frame, text="Name:", bg="#E6F2FF", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=8, sticky="e")
name_entry = Entry(frame, width=20)
name_entry.grid(row=0, column=1, padx=10, pady=8)

Label(frame, text="Date:", bg="#E6F2FF", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=8, sticky="e")
day_entry = Entry(frame, width=20)
day_entry.grid(row=1, column=1, padx=10, pady=8)

Label(frame, text="Month:", bg="#E6F2FF", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=8, sticky="e")
month_entry = Entry(frame, width=20)
month_entry.grid(row=2, column=1, padx=10, pady=8)
Label(frame, text="Year:", bg="#E6F2FF", font=("Arial", 10)).grid(row=3, column=0, padx=10, pady=8, sticky="e")
year_entry = Entry(frame, width=20)
year_entry.grid(row=3, column=1, padx=10, pady=8)

calc_button = Button(
    root,
    text="Calculate Age",
    command=calculate_age,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
)
calc_button.pack(pady=15)

result_label = Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#E6F2FF"
)
result_label.pack(pady=20)

root.mainloop()