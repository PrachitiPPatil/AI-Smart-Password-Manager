import customtkinter as ctk
from tkinter import messagebox
from master_password import MasterPassword
from gui.dashboard import Dashboard

class LoginWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.master_db = MasterPassword()

        self.title("AI Smart Password Manager")
        self.geometry("500x550")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.create_widgets()

    # -----------------------------------

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="🔐 AI Smart Password Manager",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=30)

        self.username = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Username"
        )
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Master Password",
            show="*"
        )
        self.password.pack(pady=10)

        self.show_password = ctk.CTkCheckBox(
            self,
            text="Show Password",
            command=self.toggle_password
        )
        self.show_password.pack(pady=10)

        login_btn = ctk.CTkButton(
            self,
            text="Login",
            width=250,
            command=self.login
        )
        login_btn.pack(pady=20)

    # -----------------------------------

    def toggle_password(self):

        if self.show_password.get() == 1:
            self.password.configure(show="")
        else:
            self.password.configure(show="*")

    # -----------------------------------

    def login(self):

        username = self.username.get().strip()
        password = self.password.get().strip()

        # Debug output
        print(f"Username = '{username}'")
        print(f"Password = '{password}'")

        if self.master_db.login(username, password):

            messagebox.showinfo(
                "Success",
                "Login Successful!"
            )

            self.destroy()

            from gui.dashboard import Dashboard

            dashboard = Dashboard()
            dashboard.mainloop()

        else:

            messagebox.showerror(
                "Error",
                "Invalid Username or Password"
            )