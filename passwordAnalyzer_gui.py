import tkinter as tk
from tkinter import ttk

# -------- Password Strength Logic --------
def check(password: str):
    score = 0
    feedback = []

    if len(password) < 8:
        feedback.append("📏 Make it at least 8 characters long")
    elif 8 <= len(password) <= 11:
        score += 1
    else:
        score += 2

    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("🔢 Add a number")

    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("🔠 Add an uppercase letter")

    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("🔡 Add a lowercase letter")

    if any(char in '!@#$%^&*()-_=+[]{}|;:,.<>?/' for char in password):
        score += 1
    else:
        feedback.append("✨ Add a special character")

    if score == 6:
        strength, color = "Very Strong 💪", "#3a7d44"
    elif score == 5:
        strength, color = "Strong 🌟", "#5ba85f"
    elif score == 4:
        strength, color = "Moderate 😌", "#e6b800"
    elif score == 3:
        strength, color = "Weak 😟", "#e67e22"
    else:
        strength, color = "Very Weak ❌", "#e63946"
        feedback.append("❗ Try again with improvements")

    return strength, feedback, score, color


# -------- Tkinter GUI --------
class PasswordCheckerGUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Aesthetic Password Checker 🌸")
        self.geometry("600x460")
        self.configure(bg="#fddde6")  # baby pink pastel
        self.resizable(False, False)

        # -------- Card container with darker pink --------
        self.card = tk.Frame(self, bg="#ff9eb5", bd=0, relief="flat")
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=520, height=400)

        # Title
        tk.Label(self.card, text="🔐 Password Strength Checker",
                 font=("Segoe UI", 18, "bold"),
                 bg="#ff9eb5", fg="#6a1e55").pack(pady=15)

        # Entry frame
        entry_frame = tk.Frame(self.card, bg="#ff9eb5")
        entry_frame.pack(pady=10)

        tk.Label(entry_frame, text="Enter password:",
                 font=("Segoe UI", 12, "bold"),
                 bg="#ff9eb5", fg="#6a1e55").grid(row=0, column=0, padx=(0, 8))

        self.password_var = tk.StringVar()
        self.entry = tk.Entry(entry_frame, textvariable=self.password_var,
                              show="*", width=32, font=("Segoe UI", 12), relief="solid", bd=1)
        self.entry.grid(row=0, column=1)

        # Eye toggle button 👁️ / 🙈
        self.show_var = False
        self.eye_btn = tk.Button(entry_frame, text="👁️", command=self.toggle_show,
                                 bg="#ff9eb5", fg="#6a1e55", font=("Segoe UI", 12),
                                 relief="flat", activebackground="#ff9eb5")
        self.eye_btn.grid(row=0, column=2, padx=(8, 0))

        # Check button
        tk.Button(self.card, text="Check Strength 💖", command=self.on_check,
                  font=("Segoe UI", 12, "bold"), bg="#e75480", fg="white",
                  activebackground="#d9456a", activeforeground="white",
                  padx=12, pady=6, relief="flat", bd=0).pack(pady=12)

        # Strength label
        self.strength_label = tk.Label(self.card, text="",
                                       font=("Segoe UI", 13, "bold"),
                                       bg="#ff9eb5")
        self.strength_label.pack(pady=(8, 4))

        # Progress bar (initially empty)
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("pink.Horizontal.TProgressbar", troughcolor="#f4a6b9",
                        bordercolor="#f4a6b9", background="#6a1e55", thickness=18)

        self.progress = ttk.Progressbar(self.card, orient="horizontal",
                                        mode="determinate", length=320,
                                        maximum=6, style="pink.Horizontal.TProgressbar")
        self.progress.pack(pady=(0, 10))

        # Suggestions heading
        tk.Label(self.card, text="🌸 Suggestions to improve:",
                 font=("Segoe UI", 12, "bold"),
                 bg="#ff9eb5", fg="#6a1e55").pack(pady=(8, 2))

        # Feedback box (brown aesthetic)
        self.feedback_box = tk.Text(self.card, height=6, width=60,
                                    state="disabled", wrap="word",
                                    font=("Segoe UI", 11), bg="#c49a6c", fg="white",
                                    relief="flat", bd=0, padx=8, pady=8)
        self.feedback_box.pack(padx=14, pady=(0, 10))

        self.entry.focus()

    def toggle_show(self):
        self.show_var = not self.show_var
        if self.show_var:
            self.entry.config(show="")
            self.eye_btn.config(text="🙈")
        else:
            self.entry.config(show="*")
            self.eye_btn.config(text="👁️")

    def on_check(self):
        pwd = self.password_var.get()
        strength, feedback, score, color = check(pwd)

        self.strength_label.config(text=f"Strength: {strength} ({score}/6)",
                                   fg=color)

        self.progress["value"] = score  # update progress bar only here

        # Feedback update
        self.feedback_box.config(state="normal")
        self.feedback_box.delete("1.0", tk.END)
        if feedback:
            for tip in feedback:
                self.feedback_box.insert(tk.END, f"{tip}\n")
        else:
            self.feedback_box.insert(tk.END, "💖 Perfect! Your password is super strong 🌟")
        self.feedback_box.config(state="disabled")


if __name__ == "__main__":
    app = PasswordCheckerGUI()
    app.mainloop()
