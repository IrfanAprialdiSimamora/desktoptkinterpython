import tkinter as tk

# Fungsi untuk menampilkan halaman pertama
def show_page1():
    page2.pack_forget()
    page1.pack(fill="both", expand=True)

# Fungsi untuk menampilkan halaman kedua
def show_page2():
    page1.pack_forget()
    page2.pack(fill="both", expand=True)

# Membuat aplikasi Tkinter
root = tk.Tk()
root.title("Navigasi Antar Halaman")

# Membuat frame untuk halaman pertama
page1 = tk.Frame(root)
label1 = tk.Label(page1, text="Ini adalah Halaman 1")
label1.pack(pady=20)
button_to_page2 = tk.Button(page1, text="Ke Halaman 2", command=show_page2)
button_to_page2.pack()

# Membuat frame untuk halaman kedua
page2 = tk.Frame(root)
label2 = tk.Label(page2, text="Ini adalah Halaman 2")
label2.pack(pady=20)
button_to_page1 = tk.Button(page2, text="Kembali ke Halaman 1", command=show_page1)
button_to_page1.pack()

# Menampilkan halaman pertama pada awalnya
show_page1()

# Menjalankan aplikasi
root.mainloop()
