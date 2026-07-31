import customtkinter as ctk
from tkinter import messagebox
from gui.settings_gui import SettingsFrame
from database import Database
from gui.add_password import AddPasswordFrame
from gui.view_passwords import ViewPasswordsFrame
from gui.ai_assistant_gui import AIAssistantFrame
from gui.password_generator_gui import PasswordGeneratorFrame
from gui.password_health_gui import PasswordHealthFrame
from export_csv import ExportCSV


class Dashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("AI Smart Password Manager")
        self.geometry("1200x700")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.create_layout()

    # -------------------------------------

    def create_layout(self):

        # Sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )
        self.sidebar.pack(side="left", fill="y")

        # Main Area
        self.main = ctk.CTkFrame(self)
        self.main.pack(side="right", fill="both", expand=True)

        # Title
        title = ctk.CTkLabel(
            self.sidebar,
            text="🔐 Password Manager",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=30)

        # Dashboard
        ctk.CTkButton(
            self.sidebar,
            text="🏠 Dashboard",
            width=180,
            command=self.show_dashboard
        ).pack(pady=10)

        # Add Password
        ctk.CTkButton(
            self.sidebar,
            text="🔐 Add Password",
            width=180,
            command=self.show_add_password
        ).pack(pady=10)

        # View Passwords
        ctk.CTkButton(
            self.sidebar,
            text="📁 View Passwords",
            width=180,
            command=self.show_view_passwords
        ).pack(pady=10)

        # AI Assistant
        ctk.CTkButton(
            self.sidebar,
            text="🤖 AI Assistant",
            width=180,
            command=self.show_ai_assistant
        ).pack(pady=10)

        # Password Generator
        ctk.CTkButton(
            self.sidebar,
            text="🔑 Password Generator",
            width=180,
            command=self.show_generator
        ).pack(pady=10)

        # Password Health
        ctk.CTkButton(
            self.sidebar,
            text="📊 Password Health",
            width=180,
            command=self.show_health
        ).pack(pady=10)

        # Export
        ctk.CTkButton(
            self.sidebar,
            text="📤 Export",
            width=180,
            command=self.export_passwords
        ).pack(pady=10)

        # Settings
        ctk.CTkButton(
            self.sidebar,
            text="⚙ Settings",
            width=180,
            command=self.show_settings
        ).pack(pady=10)

        self.show_dashboard()

    # -------------------------------------

    def clear_main(self):

        for widget in self.main.winfo_children():
            widget.destroy()

    # -------------------------------------

    def show_dashboard(self):

        self.clear_main()

        db = Database()

        passwords = db.get_passwords()

        total = len(passwords)

        ctk.CTkLabel(
            self.main,
            text="Dashboard",
            font=("Arial", 30, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            self.main,
            text=f"📁 Total Saved Passwords : {total}",
            font=("Arial", 22)
        ).pack(pady=20)

        ctk.CTkLabel(
            self.main,
            text="Welcome to AI Smart Password Manager",
            font=("Arial", 18)
        ).pack(pady=10)

    # -------------------------------------

    def show_add_password(self):

        self.clear_main()

        frame = AddPasswordFrame(self.main)

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    # -------------------------------------

    def show_view_passwords(self):

        self.clear_main()

        frame = ViewPasswordsFrame(self.main)

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    # -------------------------------------

    def show_ai_assistant(self):

        self.clear_main()

        frame = AIAssistantFrame(self.main)

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    # -------------------------------------

    def show_generator(self):

        self.clear_main()

        frame = PasswordGeneratorFrame(self.main)

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

    # -------------------------------------

    def show_health(self):

        self.clear_main()

        frame = PasswordHealthFrame(self.main)

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )
    def show_settings(self):
        self.clear_main()
        frame = SettingsFrame(self.main)
        frame.pack(fill="both", expand=True, padx=20, pady=20)

    # -------------------------------------

    def export_passwords(self):

        exporter = ExportCSV()

        file = exporter.export()

        messagebox.showinfo(
            "Export Successful",
            f"Passwords exported successfully!\n\nFile Name: {file}"
        )
if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()