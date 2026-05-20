import tkinter as tk
from tkinter import messagebox
import hashlib
import random
import string
import itertools
from datetime import datetime

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def generate_salt(length=8):
    characters = string.ascii_letters + string.digits
    salt = ''.join(random.choice(characters) for i in range(length))
    return salt


def salted_hash(password, salt):
    salted_password = password + salt
    return hashlib.sha256(salted_password.encode()).hexdigest()


def check_password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in "!@#$%^&*" for char in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"


def update_strength(event=None):

    password = password_entry.get()

    strength = check_password_strength(password)

    strength_label.config(text=f"Strength: {strength}")

    if strength == "Weak":
        strength_label.config(fg="red")

    elif strength == "Medium":
        strength_label.config(fg="orange")

    else:
        strength_label.config(fg="lightgreen")



def check_breached_password(password):

    try:
        with open("breached_passwords.txt", "r", encoding="utf-8", errors="ignore") as file:
            breached = file.read().splitlines()

        if password in breached:
            return True

    except:
        pass

    return False

def save_user(username, salt, hashed_password):

    print("Saving user...")

    with open("users.txt", "a") as file:

        file.write(
            username + ":" + salt + ":" + hashed_password + "\n"
        )

    print("User saved successfully")

def save_log(message):

    print("Saving log...")

    with open("security_logs.txt", "a") as file:

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        file.write(f"[{current_time}] {message}\n")

    print("Log saved successfully")

def register_user():

    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    strength = check_password_strength(password)

    if check_breached_password(password):
        messagebox.showwarning(
            "Warning",
            "Password found in breached database!"
        )

    salt = generate_salt()

    hashed = salted_hash(password, salt)

    save_user(username, salt,hashed)

    save_log(f"New user registered: {username}")

    messagebox.showinfo(
        "Success",
        "User Registered Successfully"
    )



def login_user():

    username = username_entry.get().strip()
    password = password_entry.get().strip()

    try:

        with open("users.txt", "r") as file:

            users = file.readlines()

            for user in users:

                data = user.strip().split(":")

             
                if len(data) != 3:
                    continue

                stored_username, stored_salt, stored_password = data

                if stored_username == username:

                   
                    entered_hash = salted_hash(
                        password,
                        stored_salt
                    )

                 
                    if entered_hash == stored_password:

                        save_log(
                            f"Successful login for user: {username}"
                        )

                        messagebox.showinfo(
                            "Login Success",
                            "User Authenticated Successfully"
                        )

                    else:

                        save_log(
                            f"Failed login attempt for user: {username}"
                        )

                        messagebox.showerror(
                            "Login Failed",
                            "Incorrect Password"
                        )

                    return

        messagebox.showerror(
            "Error",
            "User not found"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


def brute_force_demo():

    target = password_entry.get()

    chars = string.ascii_lowercase

    for length in range(1, 5):

        for guess in itertools.product(chars, repeat=length):

            guess_password = ''.join(guess)

            if guess_password == target:

                messagebox.showinfo(
                    "Brute Force",
                    f"Password Cracked: {guess_password}"
                )

                save_log(
                    f"Brute force demo cracked password: {guess_password}"
                )

                return

    messagebox.showinfo(
        "Brute Force",
        "Password Not Cracked"
    )


def toggle_password():

    if show_var.get():
        password_entry.config(show="")

    else:
        password_entry.config(show="*")


root = tk.Tk()

root.title("Password Security Toolkit")

root.geometry("550x600")

root.configure(bg="#1e1e1e")


heading = tk.Label(
    root,
    text="Password Security Toolkit",
    font=("Arial", 22, "bold"),
    bg="#1e1e1e",
    fg="cyan"
)

heading.pack(pady=20)



username_label = tk.Label(
    root,
    text="Username",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

username_label.pack()

username_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)

username_entry.pack(pady=10)


password_label = tk.Label(
    root,
    text="Password",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

password_label.pack()

password_entry = tk.Entry(
    root,
    width=35,
    show="*",
    font=("Arial", 12)
)

password_entry.pack(pady=10)

password_entry.bind("<KeyRelease>", update_strength)


strength_label = tk.Label(
    root,
    text="Strength: ",
    font=("Arial", 11, "bold"),
    bg="#1e1e1e",
    fg="white"
)

strength_label.pack(pady=5)

show_var = tk.BooleanVar()

show_password = tk.Checkbutton(
    root,
    text="Show Password",
    variable=show_var,
    command=toggle_password,
    bg="#1e1e1e",
    fg="white",
    selectcolor="#1e1e1e",
    font=("Arial", 10)
)

show_password.pack(pady=10)


register_button = tk.Button(
    root,
    text="Register User",
    command=register_user,
    width=25,
    bg="cyan",
    font=("Arial", 11, "bold")
)

register_button.pack(pady=10)

login_button = tk.Button(
    root,
    text="Login User",
    command=login_user,
    width=25,
    bg="lightblue",
    font=("Arial", 11, "bold")
)

login_button.pack(pady=10)

bruteforce_button = tk.Button(
    root,
    text="Brute Force Demo",
    command=brute_force_demo,
    width=25,
    bg="orange",
    font=("Arial", 11, "bold")
)

bruteforce_button.pack(pady=10)

exit_button = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    width=25,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold")
)

exit_button.pack(pady=20)

root.mainloop()