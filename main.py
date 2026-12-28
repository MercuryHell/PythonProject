from tkinter import *
from tkinter import ttk
import functions


# Настройка окна
root = Tk()
root.geometry("1000x700+470+150")
root.resizable(False, False)
root.title("ToDo-List")
root.iconbitmap(default="favicon.ico")

# Доп настройка окна
root.protocol("WM_DELETE_WINDOW", lambda: functions.finish(root))
root.attributes("-alpha", 1)

# Стиль ttk
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "MyEntry.TEntry",
    fieldbackground = "#0D146B",
    foreground = "#ffffff",
    insertcolor = "#ffffff"
)
style.configure(
    "MyPodskazka.TEntry",
    fieldbackground = "#0D146B",
    foreground = "#888888",
    insertcolor = "#ffffff"

)

# Кнопки и поля
Placeholder = "Введите свою задачу:"
text_pole = ttk.Entry(root, font=("Franklin Gothic Heavy", 14), style="MyPodskazka.TEntry")  #Поле ввода
text_pole.insert(0, Placeholder)
text_pole.place(relx=0.5, rely=0.1, anchor="center", width=400, height=50)

# Бинд элементов
text_pole.bind("<FocusIn>", lambda cursor_click: functions.in_focus(cursor_click, text_pole, Placeholder))
text_pole.bind("<FocusOut>", lambda cursor_click: functions.out_focus(cursor_click, text_pole, Placeholder))


root.mainloop()