import tkinter as tk
from tkinter import ttk
from core.base_page import BasePage

class AboutPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, bg="#e9967a")

        # Title
        title = tk.Label(
            self,
            text="WELCOME TO VILLAGE SACCO SAVINGS MANAGEMENT SYSTEM",
            font=("Times New Roman", 24, "bold"),
            fg="white",
            bg="#e9967a"
        )
        title.pack(pady=40)

        # Description
        description = tk.Label(
            self,
            text=(
                "This system helps members of the Village SACCO to:\n\n"
                "• Register new members\n"
                "• Manage savings and loans\n"
                "• Track balances and interest\n"
                "• Perform transactions easily\n\n"
                "We are committed to empowering communities through financial inclusion "
                "by offering secure record keeping."
            ),
            font=("Poor Richard", 20),
            justify="left",
            padx=20,
            fg="white",
            bg="#e9967a"
        )
        description.pack(pady=20, fill="both", expand=True)

        # Proceed button (styled)
        continue_btn = tk.Button(
            self,
            text="Proceed to Login",
            font=("Times New Roman", 14, "bold"),
            bg="white",
            fg="#e9967a",
            activebackground="#f4a460",
            activeforeground="white",
            command=lambda: controller.show_frame("LoginPage")
        )
        continue_btn.pack(pady=30)

        

