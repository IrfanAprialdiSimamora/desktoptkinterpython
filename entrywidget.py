#entrywidget
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("CobaEntry")
window.geometry('600x100')

Entry1=tkinter.Entry(window,bg="green",fg="white").pack()
Entry2=tkinter.Entry(window).pack()

window.mainloop()