import sys
import os
import ctypes

# Correction flou Windows
ctypes.windll.shcore.SetProcessDpiAwareness(1)

sys.path.append(os.path.abspath("partie2"))

import tkinter as tk
from tkinter import ttk
from partie4.controller.gui_controller import GUIController


def setup_pro_theme(root):
    style = ttk.Style(root)
    style.theme_use("clam")

    primary = "#1E88E5"
    primary_dark = "#1565C0"
    bg = "#F5F7FA"
    text = "#1A1A1A"

    root.configure(bg=bg)

    style.configure("TFrame", background=bg)
    style.configure("TLabelframe", background=bg, borderwidth=1, relief="solid")
    style.configure("TLabelframe.Label", background=bg, foreground=primary, font=("Segoe UI", 11, "bold"))
    style.configure("TLabel", background=bg, foreground=text, font=("Segoe UI", 10))

    style.configure("TButton",
                    background=primary,
                    foreground="white",
                    font=("Segoe UI", 10, "bold"),
                    padding=6)
    style.map("TButton",
              background=[("active", primary_dark)],
              relief=[("pressed", "sunken"), ("!pressed", "raised")])

    style.configure("TRadiobutton", background=bg, foreground=text, font=("Segoe UI", 10))
    style.configure("TCheckbutton", background=bg, foreground=text, font=("Segoe UI", 10))
    style.configure("TEntry", padding=4, relief="solid")


def main():
    root = tk.Tk()
    root.title("DreamPark - Interface Graphique")
    root.geometry("1100x700")

    setup_pro_theme(root)

    GUIController(root)
    root.mainloop()


if __name__ == "__main__":
    main()
