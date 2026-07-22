import tkinter as tk
from tkinter import messagebox
import random
import string


def generate_password():
    username = entry_name.get().strip()

    if username == "":
        messagebox.showerror("Error", "Please enter your username.")
        return

    # Character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{}<>?/"

    # Use username characters (letters only)
    user_chars = "".join(c for c in username if c.isalpha())

    if len(user_chars) < 3:
        user_chars += random.choice(lowercase)
        user_chars += random.choice(uppercase)

    # Ensure strong password
    password_list = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Add some username characters
    password_list.extend(random.sample(user_chars, min(3, len(user_chars))))

    # Fill remaining characters randomly
    all_characters = uppercase + lowercase + digits + symbols
    while len(password_list) < 14:
        password_list.append(random.choice(all_characters))

    # Shuffle password
    random.shuffle(password_list)
    password = "".join(password_list)

    password_var.set(password)


def copy_password():
    password = password_var.get()

    if password == "":
        messagebox.showwarning("Warning", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()
    messagebox.showinfo("Copied", "Password copied to clipboard.")


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Strong Password Generator")
root.geometry("500x300")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Strong Password Generator",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(
    frame,
    text="Username:",
    font=("Arial", 12)
).grid(row=0, column=0, padx=5, pady=5)

entry_name = tk.Entry(
    frame,
    width=30,
    font=("Arial", 12)
)
entry_name.grid(row=0, column=1, padx=5)

generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20,
    command=generate_password
)
generate_btn.pack(pady=15)

password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Courier New", 14),
    width=30,
    justify="center"
)
password_entry.pack(pady=10)

copy_btn = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 11, "bold"),
    width=15,
    command=copy_password
)
copy_btn.pack(pady=10)

root.mainloop()