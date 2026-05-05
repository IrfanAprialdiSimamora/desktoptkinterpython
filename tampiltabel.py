import mysql.connector
from tkinter import Tk, ttk

# Koneksi ke database MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bmi"
)

cursor = conn.cursor()

# Menjalankan query untuk mengambil data dari tabel
cursor.execute("SELECT * FROM tabelbmi")
rows = cursor.fetchall()

# Membuat aplikasi Tkinter
root = Tk()
root.title("Data dari MySQL")

# Membuat Treeview untuk menampilkan data
tree = ttk.Treeview(root, columns=("nama", "jeniskelamin", "usia", "beratbadan", "tinggibadan", "no"), show="headings")
tree.heading("nama", text="nama")
tree.heading("jeniskelamin", text="jeniskelamin")
tree.heading("usia", text="usia")
tree.heading("beratbadan", text="beratbadan")
tree.heading("tinggibadan", text="tinggibadan")
tree.heading("no", text="no")

# Menambahkan data ke Treeview
for row in rows:
    tree.insert("", "end", values=row)

# Menempatkan Treeview di aplikasi Tkinter
tree.pack()

# Menjalankan aplikasi
root.mainloop()

# Menutup koneksi ke database
conn.close()
