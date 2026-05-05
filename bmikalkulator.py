from tkinter import *
from tkinter import messagebox
from tkinter import Scale
import mysql.connector



app = Tk()
app.title('Aplikasi Kalkulator BMI')
# variabel
tinggibadan = DoubleVar()
beratbadan = DoubleVar()
hasil = DoubleVar()
def submit():
  global tinggibadan, beratbadan, hasil
  tb = float(tinggibadan.get())
  bb = float(beratbadan.get())
  bmi=bb/(tb*tb)
  messagebox.showinfo(message='Body Mass Indeks anda {}'.format(float(bmi)))
  db = mysql.connector.connect(
  host="localhost",
  user="root",
  passwd="",
  database="bmi"
)
  varjk = var_jk.get()
  varumur=var_usia.get()
  bmi=bmi.get()
  cursor = db.cursor()
  sql = "INSERT into tabelbmi(jeniskelamin,usia,beratbadan,tinggibadan,nama,bmi) value ('"+varjk+"','"+varumur+"','"+sp1.get()+"','"+sp2.get()+"','"+entnama.get()+"','"+bmi+"')"
  cursor.execute(sql)
  db.commit()
  db.close()
        
app.geometry('750x600')
app.configure(bg='#31c6d4')

Label(app, text='APLIKASI HITUNG INDEKS BERAT MAKSIMUM(BMI)', bg='#31c6d4', foreground='#fef5ac', font='arial 18 bold').place(x=200,y=30)
Label(app, text='Jenis Kelamin', bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=100)
Label(app, text='Usia', bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=140)
Label(app, text='Tinggi Badan', bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=220)
Label(app, text='Berat Badan', bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=260)
Label(app, text="Nama",bg='#31c6d4', foreground='#fef5ac', font='arial 12 bold').place(x=100,y=300)

entnama=Entry().place(x=550,y=300)
var_jk = StringVar()
l = Radiobutton(text="LAKI-LAKI", variable=var_jk, value="Laki-Laki",bg='#5F9EA0', fg="black").place(x=550,y=140)
p = Radiobutton(text="PEREMPUAN",variable=var_jk, value="Perempuan",bg='#5F9EA0', fg="black").place(x=650,y=140)
var_usia = StringVar()
entusia=Scale(length=100, from_=0, to=100,orien=HORIZONTAL, variable=var_usia).place(x=550,y=180)
sp1=Spinbox(app, from_=0, to=100, width=4, font='arial 10', textvariable=tinggibadan, command=submit).place(x=550,y=220)
sp2=Spinbox(app, from_=0, to=100, width=4, font='arial 10', textvariable=beratbadan, command=submit).place(x=550,y=260)

Button(app, text='BMI', foreground='white', bg='#36ae7c', width=10, command=submit).place(x=100,y=400)
Button(app, text='Submit', foreground='white', bg='#36ae7c', width=10, command=submit).place(x=300,y=400)
app.mainloop()


