#buttonwidget
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("CobaButton")
window.geometry('600x100')

tombol1=tkinter.Button(window, text="Home").pack()
tombol2=tkinter.Button(window, text="Informasi").pack()

window.mainloop()