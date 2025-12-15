import tkinter as tk
from tkinter import messagebox
from core.base_page import BasePage
import sqlite3
from db import get_connection

class RegistrationPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, bg="#cd8162")

        tk.Label(self, text="MEMBER REGISTRATION FORM",
                 fg="white", font=("Times New Roman", 26, "bold"), bg="#cd8162").pack(pady=20)

        fields = ["First Name", "Last Name", "Username", "Email", "Phone Number", "Password"]

        form = tk.Frame(self, bg="#cd8162")
        form.pack(pady=10)

        self.entries = {}
        for i, field in enumerate(fields):
            tk.Label(form, text=field, font=("Poor Richard", 13), bg="#cd8162").grid(row=i, column=0, padx=10, pady=6, sticky="e")
            e = tk.Entry(form, bg="#ee6363", font=("Arial", 13), width=35, show="*" if field == "Password" else "")
            e.grid(row=i, column=1, padx=10, pady=6)
            self.entries[field] = e

        btns = tk.Frame(self, bg="#cd8162")
        btns.pack(pady=20)

        tk.Button(btns, text="Register", font=("Times New Roman", 14),
                  bg="#008000", fg="white", command=self.register_member).grid(row=0, column=0, padx=10)

        tk.Button(btns, text="Back to login", font=("Times New Roman", 14),
                  bg="#99ff99", command=lambda: controller.show_frame("LoginPage")).grid(row=0, column=1, padx=10)

    def register_member(self):
        first = self.entries["First Name"].get().strip()
        last = self.entries["Last Name"].get().strip()
        username = self.entries["Username"].get().strip()
        email = self.entries["Email"].get().strip()
        phone = self.entries["Phone Number"].get().strip()
        password = self.entries["Password"].get().strip()

        if not first or not last or not username or not password:
            messagebox.showerror("Error", "First Name, Last Name, Username, and Password are required.")
            return

        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO users (username, password, first_name, last_name, email, phone)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (username, password, first, last, email, phone))
            conn.commit()
            
            for e in self.entries.values():
                e.delete(0, tk.END)
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Username already exists. Please choose another.")
        finally:
            conn.close()
