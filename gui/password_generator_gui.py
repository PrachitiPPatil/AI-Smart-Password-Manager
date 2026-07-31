import customtkinter as ctk
from tkinter import messagebox

from password_generator import PasswordGenerator


class PasswordGeneratorFrame(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.generator = PasswordGenerator()

        self.create_widgets()

    # ----------------------------------

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="Password Generator",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        ctk.CTkLabel(
            self,
            text="Password Length"
        ).pack()

        self.length = ctk.CTkEntry(
            self,
            width=200,
            placeholder_text="Enter Length (Example: 12)"
        )
        self.length.pack(pady=10)

        generate_btn = ctk.CTkButton(
            self,
            text="Generate Password",
            command=self.generate_password
        )
        generate_btn.pack(pady=10)

        self.result = ctk.CTkEntry(
            self,
            width=450
        )
        self.result.pack(pady=20)

        copy_btn = ctk.CTkButton(
            self,
            text="Copy Password",
            command=self.copy_password
        )
        copy_btn.pack()

    # ----------------------------------

    def generate_password(self):

        length = self.length.get()

        if length == "":
            length = 12

        else:
            length = int(length)

        password = self.generator.generate_password(length)

        self.result.delete(0, "end")
        self.result.insert(0, password)

    # ----------------------------------

    def copy_password(self):

        password = self.result.get()

        if password == "":
            messagebox.showwarning(
                "Warning",
                "Generate a password first."
            )
            return

        self.clipboard_clear()
        self.clipboard_append(password)

        messagebox.showinfo(
            "Success",
            "Password copied successfully!"
        )