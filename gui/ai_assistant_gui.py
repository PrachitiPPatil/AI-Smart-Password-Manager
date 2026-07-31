import customtkinter as ctk
from tkinter import messagebox

from ai_assistant import ask_ai


class AIAssistantFrame(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.create_widgets()

    # -------------------------------------

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="🤖 AI Security Assistant",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        self.question = ctk.CTkTextbox(
            self,
            width=700,
            height=120
        )
        self.question.pack(pady=10)

        self.question.insert(
            "1.0",
            "Ask anything about passwords..."
        )

        ask_btn = ctk.CTkButton(
            self,
            text="Ask AI",
            command=self.ask_question
        )
        ask_btn.pack(pady=10)

        self.answer = ctk.CTkTextbox(
            self,
            width=700,
            height=300
        )
        self.answer.pack(pady=20)

    # -------------------------------------

    def ask_question(self):

        question = self.question.get("1.0", "end").strip()

        if question == "":
            messagebox.showwarning(
                "Warning",
                "Please enter a question."
            )
            return

        self.answer.delete("1.0", "end")

        self.answer.insert(
            "1.0",
            "Thinking...\n"
        )

        response = ask_ai(question)

        self.answer.delete("1.0", "end")

        self.answer.insert(
            "1.0",
            response
        )