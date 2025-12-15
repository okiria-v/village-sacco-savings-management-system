import tkinter as tk

class AppController(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Village SACCO Savings Management System")
        self.geometry("1000x700")
        self.frames = {}
        self.state("zoomed")

    def register_pages(self, pages):
        """Register all pages in the app."""
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)


        for PageClass in pages:
            page_name = PageClass.__name__
            frame = PageClass(container, self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

    def show_frame(self, page_name):
        """Show a frame for the given page name."""
        frame = self.frames[page_name]
        frame.tkraise()
