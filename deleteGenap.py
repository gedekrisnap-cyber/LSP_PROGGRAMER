import mysql.connector # untuk mengimport api mysql connector yang bisa menghubungkan antara mysql dengan python

connect = mysql.connector.connect(
    host="127.0.0.1", 
    user="root",
    password="",
    db="lsp_proggramer"
) # ini adalah kofigurasi untuk login ke mysql 

cursor = connect.cursor() # melakukan koneksi ke mysql 
cursor.execute("SELECT * FROM `data`") # membuat query untuk melihat isi database
hasil = cursor.fetchall() # hasil dari execute (berupa data) akan disimpan ke variable hasil

if hasil : # pada if ini melakukan filterisasi apakah variable ini menyimpan data atau tidak 
    for data in hasil: # data berupa array akan di pilah dan di masukan ke dalam variable data 
        if data[0] %2 == 0: # disini if berfungsi untuk filterisasi apakah data merupakan bilangan genap atau tidak
            query = "DELETE FROM `data` WHERE `id` = %s" # ini merupakan query yang akan di pakai untuk menghapus data value tertentu
            cursor.execute(query,(data[0],)) # pada kodingan ini memuat execute yang akan di jalankan 
            connect.commit() # pada tahap ini python akan menjalankan query menghapus 
            if cursor.rowcount > 0:# disini rowcount berfungsi untuk melihat row berapa yang telah berubah
                print("bilangan Genap ke",data[0],"berhasil di hapus") # disini menampilkan ke terminal bahwa value genap telah berhasil terhapus
            else:
                print("bilangan gagal di hapus") # ini akan jalan kalau value gagal terhapus
else:
    print("tidak valid") # ini akan jalan jika ada kesalahan 


