import tkinter as tk
from tkinter import messagebox
import random
import json
import os
import pyperclip

DATA_FILE = "data.json"

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    numbers = list("0123456789")
    symbols = list("!#$%&()*+")
    password_list = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_list += [random.choice(symbols) for _ in range(random.randint(2, 4))]
    password_list += [random.choice(numbers) for _ in range(random.randint(2, 4))]
    random.shuffle(password_list)
    password = "".join(password_list)
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {website: {"email": email, "password": password}}
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any fields empty.")
        return
    try:
        with open(DATA_FILE, "r") as data_file:
            data = json.load(data_file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    data.update(new_data)
    with open(DATA_FILE, "w") as data_file:
        json.dump(data, data_file, indent=4)
    website_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

# ---------------------------- FIND PASSWORD ------------------------------- #
def find_password():
    website = website_entry.get()
    try:
        with open(DATA_FILE, "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No data file found.")
        return
    except json.JSONDecodeError:
        messagebox.showinfo(title="Error", message="Data file is empty or corrupted.")
        return
    if website in data:
        email = data[website]["email"]
        password = data[website]["password"]
        messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        pyperclip.copy(password)
    else:
        messagebox.showinfo(title="Error", message=f"No details for {website} exists.")

# ---------------------------- UI SETUP ------------------------------- #
window = tk.Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = tk.Canvas(height=200, width=200)
try:
    logo_img = tk.PhotoImage(file="logo.png")
    canvas.create_image(100, 100, image=logo_img)
except tk.TclError:
    canvas.create_text(100, 100, text="🔐", font=("Arial", 48))
canvas.grid(row=0, column=1)

tk.Label(text="Website:").grid(row=1, column=0)
tk.Label(text="Email/Username:").grid(row=2, column=0)
tk.Label(text="Password:").grid(row=3, column=0)

website_entry = tk.Entry(width=21)
website_entry.grid(row=1, column=1)
website_entry.focus()
email_entry = tk.Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(0, "you@example.com")
password_entry = tk.Entry(width=21)
password_entry.grid(row=3, column=1)

tk.Button(text="Search", width=13, command=find_password).grid(row=1, column=2)
tk.Button(text="Generate Password", command=generate_password).grid(row=3, column=2)
tk.Button(text="Add", width=36, command=save).grid(row=4, column=1, columnspan=2)

if __name__ == "__main__":
    window.mainloop()
