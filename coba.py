import mysql.connector
import os

db = mysql.connector.connect(
  host="localhost",
  user="root",
  passwd="",
  database="datasiswa"
)
def insert(db):
    nama=input("Nama=")
    alamat=input("Alamat=")
    val=(nama,alamat)
    cursor=db.cursor()
    sql="INSERT INTO siswa(nama,alamat) VALUES(%s,%s)"
    cursor.execute(sql,val)
    db.commit()
    print("{} Data berhasil disimpan".format(cursor.rowcount))
def tampil(db):
    cursor=db.cursor()
    sql="SELECT * FROM siswa"
    cursor.execute(sql)
    result=cursor.fetchall()
    for data in result:
        print (data)
def update(db):
    cursor=db.cursor()
    tampil(db)
    no=input("No>")
    nama=input("Nama Baru=")
    alamat=input("Alamat Baru=")

    sql="UPDATE siswa SET nama=%s alamat=%s WHERE no=%s)"
    val=(nama,alamat,no)
    cursor.execute(sql,val)
    db.commit()
    print("{} Data berhasil diubah".format(cursor.rowcount))
def hapus(db):
    cursor=db.cursor()
    tampil(db)
    no=input("No>")
    sql="DELETE FROM siswa WHERE no=%s"
    val=(no,)
    cursor.execute(sql,val)
    db.commit()
    print("{} Data berhasil dihapus".format(cursor.rowcount))
def menu(db):
    print("Aplikasi Data Siswa")
    print("1. Masukkan data")
    print("2. Tampilkan data")
    print("3. Edit data")
    print("4. Hapus data")
    print("0. Keluar")
    menu=input("Pilih Menu>")

    os.system("clear")

    if menu=="1":
        insert(db)
    elif menu=="2":
        tampil(db)
    elif menu=="3":
        update(db)
    elif menu=="4":
        hapus(db)
    elif menu=="0":
        exit()
    else:
        print("Menu salah!")

if __name__ == "__main__":
    while(True):
        menu(db)

