import tkinter
from tkinter import*
from cgitb import text
import mysql.connector
from tkinter import messagebox

window=tkinter.Tk()
window.title("database")
window.geometry('750x600')
window.configure(bg='#31c6d4')
def submit():
    db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="bmi"
)
    varjk = var_jk.get()
    varumur=var_usia.get()

    cursor = db.cursor()
    sql = "INSERT into tabelbmi(nama,jeniskelamin,usia,beratbadan,tinggibadan) value ('"+entnama.get()+"','"+varjk+"','"+varumur+"','"+entbb.get()+"','"+enttb.get()+"')"
    cursor.execute(sql)
    db.commit()
    messagebox.showinfo("information", "Data Berhasil Disimpan...")
    db.close()

Label(window, text='Data Berat Dan Tinggi Badan', bg='#31c6d4', foreground='#fef5ac', font='arial 18 bold').place(x=200,y=30)

lblnama=Label(window, text="Nama",bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=100)
lbljenis=Label(window, text="Jenis Kelamin",bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=140)
lblusia=Label(window, text="Usia",bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=180)
lblbb=Label(window, text="Berat Badan",bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=220)
lbltb=Label(window, text="Tinggi Badan",bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=260)
#lblbmi=Label(window, text="BMI").place(x=100,y=300)

entnama=Entry()
var_jk = StringVar()
l = Radiobutton(text="LAKI-LAKI", variable=var_jk, value="Laki-Laki",bg='#5F9EA0', fg="black")
p = Radiobutton(text="PEREMPUAN",variable=var_jk, value="Perempuan",bg='#5F9EA0', fg="black")
var_usia = StringVar()
entusia=Scale(length=100, from_=0, to=100,orien=HORIZONTAL, variable=var_usia)
entbb=Spinbox(window, from_=0, to=1000, width=4, font='arial 10')
enttb=Spinbox(window, from_=0, to=1000, width=4, font='arial 10')
#entbmi=Entry()

entnama.place(x=300,y=100)
l.place(x=300,y=140)
p.place(x=400,y=140)
entusia.place(x=300,y=180)
entbb.place(x=300,y=220)
enttb.place(x=300,y=260)
#entbmi.grid(row=5,column=1)

submit_btn=Button(window,text="Submit",foreground='white', bg='#36ae7c', width=10, command=submit).place(x=150,y=400)
#submit_btn.grid(row=6,column=0)
window.mainloop()