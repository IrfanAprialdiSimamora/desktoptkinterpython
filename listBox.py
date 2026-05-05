#ListBox
import tkinter
from tkinter import Listbox

window=tkinter.Tk()
window.title("CobaListBox")
window.geometry('600x100')

ListB=tkinter.Listbox(window)
ListB.insert(1,"Phyton")
ListB.insert(2,"PHP")
ListB.insert(3,"Java")
ListB.insert(4,"C")
ListB.insert(5,"C++")
ListB.pack()
window.mainloop()