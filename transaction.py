import tkinter as tk
from tkinter import ttk, messagebox
from core.base_page import BasePage

# Dummy members list 
members = [
    {"name": "Butera Marcel", "savings": 50000, "loan": 20000, "interest": 0, "balance": 30000},
    {"name": "Jovia Maris", "savings": 75000, "loan": 30000, "interest": 0, "balance": 45000},
    {"name": "Peter Okello", "savings": 60000, "loan": 25000, "interest": 0, "balance": 35000},
]

class TransactionPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller, bg="#cd3278")

        tk.Label(
            self,
            text="TRANSACTIONS AND MEMBER`S SUMMARIES",
            font=("Arial", 26, "bold"),
            bg="#cd3278"
        ).pack(pady=20)

        # Panel for inputs
        panel = tk.Frame(self, bg="#cd3278")
        panel.pack(pady=10)

        # Dropdown for selecting member
        tk.Label(panel, text="MEMBER", font=("Times New Roman", 14), bg="#cd3278").grid(row=0, column=0, padx=10, pady=6, sticky="e")
        self.member_var = tk.StringVar()
        self.member_dropdown = ttk.Combobox(panel, textvariable=self.member_var, font=("Times New Roman", 14), width=28, state="readonly")
        self.member_dropdown.grid(row=0, column=1, padx=10, pady=6)

        # Transaction inputs
        tk.Label(panel, text="WEEKLY SAVINGS", font=("Times New Roman", 14), bg="#cd3278").grid(row=1, column=0, padx=10, pady=6, sticky="e")
        self.sav_e = tk.Entry(panel, bg="#cd3278", font=("Times New Roman", 14), width=30)
        self.sav_e.grid(row=1, column=1, padx=10, pady=6)

        tk.Label(panel, text="LOAN TAKEN", font=("Times New Roman", 14), bg="#cd3278").grid(row=2, column=0, padx=10, pady=6, sticky="e")
        self.loan_e = tk.Entry(panel, bg="#cd3278", font=("Times New Roman", 14), width=30)
        self.loan_e.grid(row=2, column=1, padx=10, pady=6)

        tk.Label(panel, text="INTEREST PAID", font=("Times New Roman", 14), bg="#cd3278").grid(row=3, column=0, padx=10, pady=6, sticky="e")
        self.int_e = tk.Entry(panel, bg="#cd3278", font=("Times New Roman", 14), width=30)
        self.int_e.grid(row=3, column=1, padx=10, pady=6)

        # Action buttons
        actions = tk.Frame(self, bg="#cd3278")
        actions.pack(pady=10)
        tk.Button(actions, text="RECORD TRANSACTION", font=("Times New Roman", 14), bg="#4c6fff", fg="white",
                  command=self.record_transaction).grid(row=0, column=0, padx=10)
        tk.Button(actions, text="BACK TO SAVINGS", font=("Times New Roman", 14), bg="#b0b7c3",
                  command=lambda: controller.show_frame("SavingsPage")).grid(row=0, column=1, padx=10)
        tk.Button(actions, text="LOG OUT", font=("Times New Roman", 14), bg="#ff6666", fg="white",
                  command=lambda: controller.show_frame("LoginPage")).grid(row=0, column=2, padx=10)

        # Summary viewer
        box = tk.Frame(self, bg="#cd3278", bd=1, relief="solid")
        box.pack(padx=20, pady=20, fill="both", expand=True)
        tk.Label(box, text="MEMBER SUMMARY", font=("Times New Roman", 16, "bold"), bg="#cd3278").pack(pady=10)
        self.summary = tk.Text(box, height=15, font=("Times New Roman", 12), bg="#cd3278")
        self.summary.pack(padx=10, pady=10, fill="both", expand=True)

        self.refresh_member_dropdown()
        self.refresh_summary()

    def refresh_member_dropdown(self):
        self.member_dropdown["values"] = [m["name"] for m in members]
        current = self.member_var.get()
        names = [m["name"] for m in members]
        if current in names:
            self.member_var.set(current)
        elif names:
            self.member_var.set(names[0])
        else:
            self.member_var.set("")

    def record_transaction(self):
        name = self.member_var.get()
        if not name:
            messagebox.showerror("Error", "Please select a member.")
            return
        try:
            sav = int(self.sav_e.get() or 0)
            loan = int(self.loan_e.get() or 0)
            intr = int(self.int_e.get() or 0)
        except ValueError:
            messagebox.showerror("Error", "Use numbers for savings, loan, and interest.")
            return

        # Update member transactions
        for m in members:
            if m["name"] == name:
                m["savings"] += sav
                m["loan"] += loan
                m["interest"] += intr
                m["balance"] = m["savings"] - m["loan"] - m["interest"]
                break

        # Clear inputs
        self.sav_e.delete(0, tk.END)
        self.loan_e.delete(0, tk.END)
        self.int_e.delete(0, tk.END)

        # Refresh UI
        self.refresh_summary()
        if "SavingsPage" in self.controller.frames:
            self.controller.frames["SavingsPage"].refresh_table()

        
    def refresh_summary(self):
        self.summary.delete("1.0", tk.END)
        lines = []
        for m in members:
            lines.append(
                f"{m['name']} | Savings: {m['savings']} | Loan: {m['loan']} | Interest: {m['interest']} | Balance: {m['balance']}"
            )
        self.summary.insert(tk.END, "\n".join(lines))
