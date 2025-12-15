import tkinter as tk
from tkinter import messagebox
from core.base_page import BasePage
from db import get_connection

class LoginPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, bg="#e9967a")

        tk.Label(self, text="VILLAGE SACCO SAVINGS MANAGEMENT SYSTEM",
                 font=("Times New Roman", 26, "bold"), bg="#deb887").pack(pady=20)
        tk.Label(self, text="LOGIN PAGE",
                 font=("Times New Roman", 24, "bold"), bg="#e9967a").pack(pady=20)

        form = tk.Frame(self, bg="#e9967a")
        form.pack(pady=10)

        tk.Label(form, text="USERNAME", font=("Times New Roman", 14), bg="#e9967a").grid(row=0, column=0, padx=10, pady=6, sticky="e")
        self.user_e = tk.Entry(form, font=("Times New Roman", 14), width=30, bg="#e9967a")
        self.user_e.grid(row=0, column=1, padx=10, pady=6)

        tk.Label(form, text="PASSWORD", font=("Times New Roman", 14), bg="#e9967a").grid(row=1, column=0, padx=10, pady=6, sticky="e")
        self.pass_e = tk.Entry(form, font=("Times New Roman", 14), width=30, show="*", bg="#e9967a")
        self.pass_e.grid(row=1, column=1, padx=10, pady=6)

        btns = tk.Frame(self, bg="#e9967a")
        btns.pack(pady=20)

        tk.Button(btns, text="LOGIN", font=("Times New Roman", 14),
                  bg="#e9967a", fg="white", command=self.login).grid(row=1, column=0, padx=10)

        tk.Button(btns, text="GO TO REGISTER", font=("Times New Roman", 14),
                  bg="#008000", command=lambda: controller.show_frame("RegistrationPage")).grid(row=2, column=0, padx=10)

    def login(self):
        username = self.user_e.get().strip()
        password = self.pass_e.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password.")
            return

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            
            self.controller.show_frame("SavingsPage")
        else:
            messagebox.showerror("Login Failed", "Invalid username or password. Please try again or register.")
