from tkinter import *

def check_strength():
    password = password_entry.get()
    length = len(password)

    if length == 0:
        result.config(text="Please enter a password.", fg="red")
    elif length < 6:
        result.config(text="Weak Password", fg="red")
    elif length < 10:
        result.config(text="Medium Password", fg="orange")
    else:
        result.config(text="Strong Password", fg="green")

# Create window
root = Tk()
root.title("Password Strength Checker")
root.geometry("400x250")

# Heading
Label(root, text="Password Strength Checker",
      font=("Arial", 16, "bold")).pack(pady=10)

# Password Label
Label(root, text="Enter Password:",
      font=("Arial", 12)).pack()

# Password Entry
password_entry = Entry(root, width=30, show="*", font=("Arial", 12))
password_entry.pack(pady=5)

# Check Button
Button(root, text="Check Strength",
       command=check_strength,
       font=("Arial", 12)).pack(pady=10)

# Result Label
result = Label(root, text="", font=("Arial", 12, "bold"))
result.pack(pady=10)

# Run Application
root.mainloop()