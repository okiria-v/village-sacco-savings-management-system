import tkinter as tk

class BasePage(tk.Frame):
    def __init__(self, parent, controller, bg="#ffffff"):
        super().__init__(parent, bg=bg)
        self.controller = controller
