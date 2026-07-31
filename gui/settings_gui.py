import customtkinter as ctk

class SettingsFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.pack(fill="both", expand=True, padx=20, pady=20)

        # Title
        title = ctk.CTkLabel(self, text="Settings", font=("Arial", 24, "bold"))
        title.pack(pady=20)

        # Appearance Mode
        ctk.CTkLabel(self, text="Appearance Mode").pack(anchor="w", padx=10)

        self.mode_option = ctk.CTkOptionMenu(
            self,
            values=["Dark", "Light", "System"]
        )
        self.mode_option.set("Dark")
        self.mode_option.pack(fill="x", padx=10, pady=10)

        # Theme
        ctk.CTkLabel(self, text="Color Theme").pack(anchor="w", padx=10)

        self.theme_option = ctk.CTkOptionMenu(
            self,
            values=["blue", "green", "dark-blue"]
        )
        self.theme_option.set("blue")
        self.theme_option.pack(fill="x", padx=10, pady=10)

        # Save Button
        save_btn = ctk.CTkButton(
            self,
            text="Save Settings",
            command=self.save_settings
        )
        save_btn.pack(pady=20)

    def save_settings(self):
        ctk.set_appearance_mode(self.mode_option.get())
        print("Settings Saved!")

if __name__ == "__main__":
    app = ctk.CTk()
    app.geometry("500x350")
    app.title("Settings")

    SettingsFrame(app)

    app.mainloop()