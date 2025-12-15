import tkinter as tk
from tkinter import ttk, messagebox
from core.base_page import BasePage
from db import get_connection

class SavingsPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, bg="#ffb5c5")

        # Header
        header = tk.Frame(self, bg="#ffc0cb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="SAVINGS MANAGEMENT PAGE",
            font=("Times New Roman", 26, "bold"),
            bg="#ffc0cb"
        ).pack(side="left", padx=20, pady=20)

        tk.Button(
            header,
            text="Add member",
            font=("Times New Roman", 14),
            bg="#ff7f50",
            fg="white",
            command=self.open_add_member_dialog
        ).pack(side="right", padx=20, pady=20)

        # Style for Treeview
        style = ttk.Style()
        style.configure("Custom.Treeview",
                        background="#ffb5c5",
                        fieldbackground="#ffb5c5",
                        foreground="black")
        style.configure("Custom.Treeview.Heading",
                        background="#ffb5c5",
                        foreground="black",
                        font=("Times New Roman", 12, "bold"))

        # Table
        cols = ("NAME", "SAVINGS", "LOAN", "INTEREST PAID", "BALANCE")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=15, style="Custom.Treeview")
        for col in cols:
            self.tree.heading(col, text=col)
        self.tree.column("NAME", width=240)
        self.tree.column("SAVINGS", width=140, anchor="e")
        self.tree.column("LOAN", width=140, anchor="e")
        self.tree.column("INTEREST PAID", width=140, anchor="e")
        self.tree.column("BALANCE", width=140, anchor="e")
        self.tree.pack(padx=20, pady=10, fill="x")

        # Navigation
        nav = tk.Frame(self, bg="#ffb5c5")
        nav.pack(pady=10)
        tk.Button(
            nav,
            text="GO TO TRANSACTION",
            font=("Times New Roman", 14),
            bg="#ee82ee",
            command=lambda: controller.show_frame("TransactionPage")
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            nav,
            text="LOG OUT",
            font=("Times New Roman", 14),
            bg="#ff6666",
            fg="white",
            command=lambda: controller.show_frame("LoginPage")
        ).grid(row=0, column=1, padx=10)

        self.refresh_table()

    def refresh_table(self):
        """Reload members from DB into the table."""
        # Clear table
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Load members from DB
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, savings, loan, interest, balance FROM members")
        for name, savings, loan, interest, balance in cursor.fetchall():
            self.tree.insert("", "end", values=(name, savings, loan, interest, balance))
        conn.close()

    def open_add_member_dialog(self):
        """Dialog to add a new member."""
        win = tk.Toplevel(self)
        win.title("Add member")
        win.geometry("420x350")
        win.configure(bg="#ffe4e1")

        tk.Label(win, text="Add member", font=("Times New Roman", 18, "bold"), bg="#ffe4e1").pack(pady=10)

        form = tk.Frame(win, bg="#ffc0cb")
        form.pack(pady=5, fill="both", expand=True)

        # Fields
        tk.Label(form, text="Name", font=("Times New Roman", 13), bg="#ffc0cb").grid(row=0, column=0, padx=8, pady=6, sticky="e")
        name_e = tk.Entry(form, bg="#fff0f5", font=("Times New Roman", 13), width=26)
        name_e.grid(row=0, column=1, padx=8, pady=6)

        tk.Label(form, text="Initial savings", font=("Times New Roman", 13), bg="#ffc0cb").grid(row=1, column=0, padx=8, pady=6, sticky="e")
        sav_e = tk.Entry(form, bg="#fff0f5", font=("Times New Roman", 13), width=26)
        sav_e.grid(row=1, column=1, padx=8, pady=6)

        tk.Label(form, text="Initial loan", font=("Times New Roman", 13), bg="#ffc0cb").grid(row=2, column=0, padx=8, pady=6, sticky="e")
        loan_e = tk.Entry(form, bg="#fff0f5", font=("Times New Roman", 13), width=26)
        loan_e.grid(row=2, column=1, padx=8, pady=6)

        tk.Label(form, text="Initial interest paid", font=("Times New Roman", 13), bg="#ffc0cb").grid(row=3, column=0, padx=8, pady=6, sticky="e")
        int_e = tk.Entry(form, bg="#fff0f5", font=("Times New Roman", 13), width=26)
        int_e.grid(row=3, column=1, padx=8, pady=6)

        def save():
            name = name_e.get().strip()
            if not name:
                messagebox.showerror("Error", "Name is required.")
                return
            try:
                sav = int(sav_e.get() or 0)
                loan = int(loan_e.get() or 0)
                intr = int(int_e.get() or 0)
            except ValueError:
                messagebox.showerror("Error", "Use numbers for savings, loan, and interest.")
                return

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM members WHERE LOWER(name)=?", (name.lower(),))
            if cursor.fetchone():
                messagebox.showerror("Error", "Member already exists.")
                conn.close()
                return

            bal = sav - loan - intr
            cursor.execute("INSERT INTO members (name, savings, loan, interest, balance) VALUES (?, ?, ?, ?, ?)",
                           (name, sav, loan, intr, bal))
            conn.commit()
            conn.close()

            self.refresh_table()

            if "TransactionPage" in self.controller.frames:
                self.controller.frames["TransactionPage"].refresh_member_dropdown()

            win.destroy()

        tk.Button(win, text="Save", font=("Times New Roman", 13), bg="#33cc33", fg="white", command=save).pack(pady=12)
