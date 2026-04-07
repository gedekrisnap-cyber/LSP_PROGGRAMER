import os
from Persegi import Persegi
from PersegiPanjang import PersegiPanjang
from Segitiga import Segitiga

def terminalClear(): # digunakan untuk clear terminal
     if os.name == "nt":
          os.system("cls")
     else:
          os.system("clear")

def KelilingOrLuas(message): # fungsi yang digunakan untuk konfirmasi inputan user mengenai pemilihan menghitung luas atau keliling
    terminalClear()
    print(message)
    print("(1) menghitung Luas")
    print("(2) menghitung Keliling")
    print("(0) keluar")
    return input("masukan inputan anda 1/2/0= ")

class main:
    while True:
        print("\n")
        print("selamat datang di Operasi Keliling dan luas ")
        print("pilih salah satu bangun ruang ")
        print("(1) persegi")
        print("(2) persegi Panjang")
        print("(3) Segitiga")
        print("(0) kembali")
        inputanPilihanBangun = input("silahkan pilih angka 1/2/3 = ")
        terminalClear()
        if inputanPilihanBangun == "0":
            terminalClear()
            print("terimakasih Telah menggunakan kode saya --krisna")
            break

        if inputanPilihanBangun == "1":
            pilihanUser = KelilingOrLuas("persegi")
                
            if pilihanUser == "0":
                continue
            elif pilihanUser == "1":
                sisi1 = int(input("masukan sisi 1= "))
                terminalClear()
                obj = Persegi(sisi1)
                print(" hasil Luas = ",obj.hitungLuas())
            elif pilihanUser == "2":
                terminalClear()
                sisi1 = int(input("masukan sisi 1= "))
                obj = Persegi(sisi1)
                print("hasil Keliling Persegi = ",obj.hitungKeliling())

        elif inputanPilihanBangun == "2":
                pilihanUser = KelilingOrLuas("Persegi Panjang")
                if pilihanUser == "0":
                    terminalClear()
                    continue
                elif pilihanUser == "1":
                     terminalClear()
                     userluasInputPanjang = int(input("masukan panjang = "))
                     userluasInputLebar = int(input("masukan lebar = "))
                     print("hasil luas persegi panjang = ",PersegiPanjang.hitungLuas(userluasInputLebar,userluasInputPanjang))
                elif pilihanUser == "2":
                     terminalClear()
                     userluasInputPanjang = int(input("masukan panjang = "))
                     userluasInputLebar = int(input("masukan lebar = "))
                     print("hasil luas keliling panjang = ",PersegiPanjang.hitungKeliling(userluasInputLebar,userluasInputPanjang))
                     
        elif inputanPilihanBangun == "3":
                terminalClear()
                pilihanUser = KelilingOrLuas("segitiga")

                if pilihanUser == "0":
                     terminalClear()
                     continue
                elif pilihanUser == "1":
                     terminalClear()
                     alasInput = int(input("masukan alas segitiga = "))
                     tinggiInput = int(input("masukan tinggi segitiga = "))
                     print("hasil luas segitiga  = ",Segitiga.hitungLuas(alasInput,tinggiInput))
                elif pilihanUser == "2":
                     terminalClear()
                     sisi1 = int(input("masukan sisi1 segitiga = "))
                     sisi2 = int(input("masukan sisi2 segitiga = "))
                     sisi3 = int(input("masukan sisi3 segitiga = "))
                     print("hasil keliling segitiga  = ",Segitiga.hitungKeliling(sisi1,sisi2,sisi3))

