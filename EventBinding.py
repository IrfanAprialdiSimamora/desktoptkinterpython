#Event Binding
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("Coba")
window.geometry('600x100')

def say_hello():
    tkinter.Label(window,text="Hello").pack()
tkinter.Button(window, text="Click me!",command=say_hello).pack()

window.mainloop()