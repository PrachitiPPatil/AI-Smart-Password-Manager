import customtkinter as ctk
from tkinter import messagebox

from database import Database


class ViewPasswordsFrame(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.db = Database()

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="Saved Passwords",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        # Search Box
        self.search_entry = ctk.CTkEntry(
            self,
            width=300,
            placeholder_text="Search Website..."
        )
        self.search_entry.pack(pady=10)

        search_btn = ctk.CTkButton(
            self,
            text="Search",
            command=self.load_passwords
        )
        search_btn.pack(pady=5)

        # Scrollable Frame
        self.scroll_frame = ctk.CTkScrollableFrame(
            self,
            width=850,
            height=500
        )
        self.scroll_frame.pack(
            pady=20,
            fill="both",
            expand=True
        )

        self.load_passwords()

    # -----------------------------------------

    def load_passwords(self):

        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        search = self.search_entry.get().lower()

        passwords = self.db.get_passwords()

        found = False

        for row in passwords:

            pid = row[0]
            website = row[1]
            username = row[2]
            password = row[3]
            category = row[4]

            if search != "" and search not in website.lower():
                continue

            found = True

            card = ctk.CTkFrame(self.scroll_frame)
            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            ctk.CTkLabel(
                card,
                text=f"Website : {website}",
                font=("Arial", 16, "bold")
            ).pack(anchor="w", padx=15, pady=5)

            ctk.CTkLabel(
                card,
                text=f"Username : {username}"
            ).pack(anchor="w", padx=15)

            # Hidden Password
            password_label = ctk.CTkLabel(
                card,
                text="Password : ********"
            )
            password_label.pack(anchor="w", padx=15)

            # Show Password Button
            show_btn = ctk.CTkButton(
                card,
                text="Show Password",
                width=130,
                command=lambda l=password_label, p=password:
                l.configure(text=f"Password : {p}")
            )
            show_btn.pack(pady=5)

            ctk.CTkLabel(
                card,
                text=f"Category : {category}"
            ).pack(anchor="w", padx=15)

            delete_btn = ctk.CTkButton(
                card,
                text="Delete",
                fg_color="red",
                command=lambda x=pid: self.delete_password(x)
            )
            delete_btn.pack(pady=10)

        if not found:

            ctk.CTkLabel(
                self.scroll_frame,
                text="No Password Found"
            ).pack(pady=20)

    # -----------------------------------------

    def delete_password(self, pid):

        answer = messagebox.askyesno(
            "Delete Password",
            "Are you sure you want to delete this password?"
        )

        if answer:

            self.db.delete_password(pid)

            messagebox.showinfo(
                "Success",
                "Password Deleted Successfully!"
            )

            self.load_passwords()