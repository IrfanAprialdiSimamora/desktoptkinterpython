#pemanggilanlabel
import tkinter
from tkinter import*

window=tkinter.Tk()
window.title("CobaLabel")
window.geometry('600x100')

Label1=tkinter.Label(window, text="My First Text", font=15, bg="green",fg="white").pack()
Label2=tkinter.Label(window, text="Universitas Sulawesi Barat", font=15).pack()

window.mainloop()