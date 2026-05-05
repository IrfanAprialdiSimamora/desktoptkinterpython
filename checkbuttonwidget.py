#checkbuttonwidget
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("CobacheckButton")
window.geometry('600x100')

checkB1=Checkbutton(window, text="Laki-laki").pack()
checkB2=Checkbutton(window, text="Perempuan").pack()
window.mainloop()