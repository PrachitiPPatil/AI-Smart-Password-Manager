import customtkinter as ctk

from database import Database
from password_strength import PasswordStrength


class PasswordHealthFrame(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.db = Database()
        self.strength = PasswordStrength()

        self.create_widgets()

    # -------------------------------------

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="Password Health Report",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        passwords = self.db.get_passwords()

        total = len(passwords)
        strong = 0
        medium = 0
        weak = 0

        for row in passwords:

            password = row[3]

            result = self.strength.analyze(password)

            score = result["score"]

            if score >= 3:
                strong += 1
            elif score == 2:
                medium += 1
            else:
                weak += 1

        ctk.CTkLabel(
            self,
            text=f"Total Passwords : {total}",
            font=("Arial", 20)
        ).pack(pady=10)

        ctk.CTkLabel(
            self,
            text=f"Strong Passwords : {strong}",
            font=("Arial", 20)
        ).pack(pady=10)

        ctk.CTkLabel(
            self,
            text=f"Medium Passwords : {medium}",
            font=("Arial", 20)
        ).pack(pady=10)

        ctk.CTkLabel(
            self,
            text=f"Weak Passwords : {weak}",
            font=("Arial", 20)
        ).pack(pady=10)