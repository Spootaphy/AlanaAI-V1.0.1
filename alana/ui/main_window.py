import tkinter as tk

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Alana v4")
        self.root.configure(bg="#1E1E1E")
        self.chat_label = tk.Label(root, text="Alana Chat Window", fg="white", bg="#1E1E1E")
        self.chat_label.pack(pady=20)
