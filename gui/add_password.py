import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

from database import Database
from password_generator import PasswordGenerator
from password_strength import PasswordStrength


class AddPasswordFrame(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.db = Database()
        self.generator = PasswordGenerator()
        self.strength = PasswordStrength()

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="Add New Password",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        self.website = ctk.CTkEntry(
            self,
            width=350,
            placeholder_text="Website"
        )
        self.website.pack(pady=10)

        self.username = ctk.CTkEntry(
            self,
            width=350,
            placeholder_text="Username / Email"
        )
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(
            self,
            width=350,
            placeholder_text="Password"
        )
        self.password.pack(pady=10)

        self.category = ctk.CTkComboBox(
            self,
            width=350,
            values=[
                "Email",
                "Social Media",
                "Banking",
                "Shopping",
                "Development",
                "Others"
            ]
        )
        self.category.pack(pady=10)

        generate_btn = ctk.CTkButton(
            self,
            text="Generate Password",
            command=self.generate_password
        )
        generate_btn.pack(pady=10)

        check_btn = ctk.CTkButton(
            self,
            text="Check Strength",
            command=self.check_strength
        )
        check_btn.pack(pady=10)

        save_btn = ctk.CTkButton(
            self,
            text="Save Password",
            command=self.save_password
        )
        save_btn.pack(pady=20)

    # ----------------------------------------

    def generate_password(self):

        pwd = self.generator.generate_password()

        self.password.delete(0, "end")
        self.password.insert(0, pwd)

    # ----------------------------------------

    def check_strength(self):

        pwd = self.password.get()

        if pwd == "":
            messagebox.showwarning(
                "Warning",
                "Enter a password first."
            )
            return

        result = self.strength.analyze(pwd)

        messagebox.showinfo(
            "Password Strength",
            f"""
Score : {result['score']}/4

Crack Time :
{result['crack_time']}

Warning :
{result['warning']}

Suggestions :
{', '.join(result['suggestions'])}
"""
        )

    # ----------------------------------------

    def save_password(self):

        website = self.website.get()
        username = self.username.get()
        password = self.password.get()
        category = self.category.get()

        if not website or not username or not password:
            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        today = datetime.now().strftime("%d-%m-%Y")

        self.db.add_password(
            website,
            username,
            password,
            category,
            today,
            today
        )

        messagebox.showinfo(
            "Success",
            "Password Saved Successfully!"
        )

        self.website.delete(0, "end")
        self.username.delete(0, "end")
        self.password.delete(0, "end")