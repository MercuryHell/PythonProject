import customtkinter as ctk
from tkinter import ttk
import functions


# Настройка окна
root = ctk.CTk(fg_color="#04070D")
root.geometry("1000x700+470+150")
root.resizable(True, True)
root.title("ToDo-List")
root.iconbitmap(default="favicon.ico")

# Доп настройка окна
root.protocol("WM_DELETE_WINDOW", lambda: functions.finish(root))
root.attributes("-alpha", 1)

# Стиль ttk

# Кнопки и поля
text_pole = ctk.CTkEntry(
    root,
    width = 400,
    height = 50,
    corner_radius = 10,
    font = ("Franklin Gothic Heavy", 14), 
    fg_color = "#091326",
    text_color = "#F0F4F8",
    border_color = "#183566", 
    border_width = 2,
    placeholder_text = "Введите свою задачу:", 
    placeholder_text_color = "#7A93B8",
)

text_pole.place(relx=0.5, rely=0.1, anchor="center")

# Бинд элементов

root.mainloop()