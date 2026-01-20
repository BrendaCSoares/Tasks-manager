import tkinter as tk
from tkinter import ttk, font, messagebox, PhotoImage

#Create the window
window = tk.Tk()
window.title("Tasks Manager")
window.config(bg="#E0EEEE")
window.geometry("650x750")

reader_font = font.Font(family="Helvetica", size=24, weight="bold")
reader_label = tk.Label(window, text="My Tasks Manager", font=reader_font, bg="#E0EEEE", fg="#317070").pack(pady=20)


window.mainloop()

