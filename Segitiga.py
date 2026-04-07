from BangunDatar import BangunDatar

class Segitiga(BangunDatar):
    def _init_ (self):
        super()._init_("segitiga")

    def hitungLuas(alas:int,tinggi:int): # rumus yang digunakan untuk menghitung luas segitiga
       return (alas * tinggi) /2
    
    def hitungKeliling(sisi1:int,sisi2:int,sisi3): # rumus yang digunakan untuk menghitung keliling segitiga
       return sisi1+sisi2+sisi3
    