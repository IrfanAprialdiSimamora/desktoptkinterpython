from tkinter import *
from tkinter import messagebox,ttk
import mysql.connector

window = Tk()
window.title("Form Data Warga Negara Indonesi | Python Programing | Kelompok 3")

bg_color='#008B8B'

def Add():
    varnik = fnik.get()
    varnama = fnama.get()
    varjk = var_jk.get()
    vargd = var_gd.get()
    vartempat = ftempat.get()
    vartanggal = var_tgl.get()
    varbulan = var_bulan.get()
    vartahun =var_tahun.get()
    varalamat =falamat.get()

    mysqldb=mysql.connector.connect(host="localhost",user="root",password="",database="masyarakat")
    mycursor=mysqldb.cursor()

    try:
       sql = "INSERT INTO  registation (nik,nama,jk,gd,tempat,tanggal,bulan,tahun,alamat) VALUES (%s, %s, %s, %s, %s, %s,%s,%s,%s)"
       val = (varnik, varnama, varjk, vargd,vartempat,vartanggal,varbulan, vartahun, varalamat)
       mycursor.execute(sql, val)
       mysqldb.commit()
       messagebox.showinfo("information", "Data Berhasil Disimpan...")
       falamat.delete(0,END)
       fnik.delete(0, END)
       fnama.delete(0, END)
       ftempat.delete(0, END)
       var_jk.delete(0, END)
       var_gd.delete(0, END)
       var_tgl.delete(0, END)
       var_bulan.delete(0, END)
       var_tahun.delete(0,END)
       
       fnik.focus_set()
    except Exception as e:
       print(e)
       mysqldb.rollback()
       mysqldb.close()



def clear_text():
   fnama.delete(0, END)
   fnik.delete(0, END)
   falamat.delete(0, END)
   ftempat.delete(0, END)
 
   
def exit():
    op = messagebox.askyesno("Exit", "Anda yakin ingin keluar?")
    if op > 0:
        window.destroy()

frame1 = Frame(window, bg='#008B8B', width=800, height=70)
frame1.pack()
frame1.pack_propagate(0)
title_awal = Label(frame1, text="Kelompok 3 I PYTHON", fg='#AFEEEE', bg='#008B8B')
title_awal.pack(side=TOP, expand=YES)
f_title_awal = ("Arial", 15, "bold")
title_awal.configure(font = f_title_awal )

frame1 = Frame(window, bg='#008B8B', width=800, height=70, pady =2, bd=12, relief=GROOVE)
frame1.pack()
frame1.pack_propagate(0)
title_awal = Label(frame1, text="Data Masyarakat Desa", fg='white',font=('times new roman', 20 ,'bold'),bg=bg_color)
title_awal.pack(side=TOP, expand=YES)


frame2 = Frame(window, bg='#5F9EA0', width=800, height=450)
frame2.pack()
frame2.grid_propagate(0)

#NIK
nik = Label(frame2, text="NIK",bg='#5F9EA0', fg="white",font=11)
nik.grid(row=0,column=0, padx=120, pady=25)
fnik = Entry(frame2)
fnik.insert(0,"760402...")
fnik.grid(row=0,column=1, ipadx=20, ipady=5)

#NAMA
nama = Label(frame2, text="Nama Lengkap",bg='#5F9EA0', fg="white",font=11)
nama.grid(row=1, column=0,pady=10)
fnama = Entry(frame2)
fnama.grid(row=1, column=1,ipadx=20, ipady=5)

#JENIS_KELAMIN
var_jk = StringVar()
jk = Label(frame2, text="Jenis Kelamin",bg='#5F9EA0', fg="white",font=11).grid(row=2, column=0,pady=15)
l = Radiobutton(frame2,text="LAKI-LAKI", variable=var_jk, value="Laki-Laki",bg='#5F9EA0', fg="black").grid(row=2,column=1,ipadx=60)
p = Radiobutton(frame2,text="PEREMPUAN",variable=var_jk, value="Perempuan",bg='#5F9EA0', fg="black").grid(row=3,column=1,ipadx=60)

#GOL DARAH
list_gd = ("A", "B", "AB", "O", "Unknown")  
var_gd = StringVar()  
drplist= OptionMenu(frame2, var_gd, *list_gd)  
drplist.config(width=15)  
var_gd.set("Gol Darah")  
lb2= Label(frame2, text="Golongan Darah",font=11, bg='#5F9EA0', fg='white')  
lb2.grid(row=4, column=0) 
drplist.grid(row=4,column=1,ipadx=15, pady=20)

#TTL
ttl = Label(frame2, text="Tempat/Tanggal Lahir",bg='#5F9EA0', fg="white",font=11).grid(row=5, column=0,pady=10)

#Tempat
ftempat = Entry(frame2)
ftempat.insert(0,"Tempat lahir..")
ftempat.grid(row=5, column=1, ipadx=20, ipady=5, pady=20)

#Tanggal   
var_tgl = IntVar()
spin_box = Spinbox(
    frame2,
    from_=1,
    to=31,
    increment=1,
    textvariable=var_tgl, width=3
).grid(row=5, column=2,padx=10)

#Bulan
list_bulan = ("Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember")  
var_bulan = StringVar()  
bulan= OptionMenu(frame2, var_bulan, *list_bulan)  
bulan.config(width=10)  
var_bulan.set("Bulan")  
bulan.grid(row=5, column=3,padx=10)  

var_tahun = IntVar()
spin_box = Spinbox(
    frame2,
    from_=1945,
    to=2022,
    increment=1,
    textvariable=var_tahun, width=10
).grid(row=5, column=4, padx=10)


#ALAMAT
alamat = Label(frame2, text="Alamat",bg='#5F9EA0', fg="white",font=11).grid(row=6, column=0,pady=30, )
falamat = Entry(frame2)
falamat.insert(0,"Alamat Sekarang..")
falamat.grid(row=6,column=1,ipadx=20, ipady=20, pady=15 )

#FOOTER
frame3 = Frame(window, bg='#008B8B', width=800, height=670)
frame3.pack()
frame3.grid_propagate(0)


reset = Button(frame3,text="Clear", bg='#F0FFFF', activebackground='#00FA9A',font='arial 10 bold',command=clear_text, bd=5, relief=GROOVE)
reset.grid(row=1,column=4,ipadx=90,padx=20,ipady=4,pady=11)
kirim = Button(frame3,text="Submit",bg='#F0FFFF',activebackground='#00FA9A',font='arial 10 bold',command=Add, bd=5, relief=GROOVE)
kirim.grid(row=1,column=5,ipadx=90,ipady=4,padx=20,pady=11)
keluar = Button(frame3,text="Exit",bg='#DC143C',activebackground='#00FA9A',font='arial 10 bold',command=exit, bd=5, relief=GROOVE)
keluar.grid(row=1,column=6,ipadx=90,ipady=4,padx=20,pady=11)
window.mainloop()