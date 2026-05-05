#Manager Pack
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("CobaPack")
window.geometry('600x100')

Button1=Button(window, text="Left", bg="green").pack(side=LEFT,expand=YES, fill=Y)
Button1=Button(window, text="Top", bg="red").pack(side=TOP,expand=YES, fill=BOTH)
Button1=Button(window, text="Right", bg="blue").pack(side=LEFT,expand=YES, fill=X)
window.mainloop()