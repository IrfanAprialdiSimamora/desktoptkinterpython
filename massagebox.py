#Massagebox
import tkinter
from tkinter import messagebox

window=tkinter.Tk()
window.title("CobaMassageBox")
window.geometry('600x100')

def clicked():
    messagebox.showinfo('CobMessage','Terimakasih')
btn=tkinter.Button(window, text="Tekan",command=clicked).pack()

window.mainloop()