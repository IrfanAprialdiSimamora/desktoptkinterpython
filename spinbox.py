#spinbox
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("CobaRadioButton")
window.geometry('600x100')

spin=Spinbox(window, from_=0,to=50).pack()

window.mainloop()