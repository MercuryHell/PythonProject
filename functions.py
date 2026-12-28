# ЗДЕСЬ ХРАНЯТСЯ ВСЕ ФУНКЦИИ ДЛЯ ОСНОВНОГО ФАЙЛА С КОДОМ ЧИСЛО ДЛЯ УДОБСТВА И КРАСОТЫ КОДА
from tkinter import *
from tkinter import ttk

def finish(root):
    root.destroy()
    print("Закрытие приложения")

def in_focus(cursor_click, text_pole, Placeholder):
    if text_pole.get() == Placeholder:
        text_pole.delete(0, END)
        text_pole.configure(style="MyEntry.TEntry")

def out_focus(cursor_click, text_pole, Placeholder):
    if not text_pole.get():
        text_pole.insert(0, Placeholder)
        text_pole.configure(style="MyPodskazka.TEntry")

