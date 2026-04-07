import mysql.connector # ini merupakan library untuk mengimport api yang digunakan untuk mengakses mysql

# pada tahap ini kita melakukan inisiasi konfigurasi

connect = mysql.connector.connect(
    host="127.0.0.1", # ini merupakan host ( disini saya menggunakan xampp lokal)
    user="root",
    password="",
    db = "lsp_proggramer"
)

cursor = connect.cursor()
bilanganGenap = []
bilanganGanjil = []

#dan sekarang kita coba mengambil data dari database kita 
cursor.execute("SELECT * FROM `data`") # pada python execute digunakan untuk menjalankan perintah ke database
hasil = cursor.fetchall() # pada variable ini memuat hasil dari data yang berada di mysql

if hasil: # disini perkondisian dimana melakukan pengecekan apakah variable hasil memiliki data atau tidak
    for data in hasil: # disini melakukan foreach untuk memecah data agar mudah di eksekusi
        if data[0] %2 == 0: # pada tahap ini kode akan melakukan validasi apakah data jika %2  == 0
           bilanganGenap.append(data[0]) # kode akan melakukan validasi apakah data jika %2  == 0 akan masik ke array bilangan Genap
        else:
            bilanganGanjil.append(data[0])# kode akan ini akan masik ke array bilangan Ganjil
else:
    print("data tidak valid!") # jika data error

print("berikut bilangan Genap",bilanganGenap)#menampilakan bilangan genap di terminal
print("berikut bilangan Ganjil",bilanganGanjil)#menampilakan bilangan ganjil di terminal





