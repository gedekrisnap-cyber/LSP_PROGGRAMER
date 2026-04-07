from BangunDatar import BangunDatar

class Persegi(BangunDatar):
    def __init__(self, sisi):
        super().__init__("Persegi")
        self.sisi = sisi

    def hitungLuas(self): # rumus yang digunakan untuk menghitung luas persegi
        return self.sisi ** 2

    def hitungKeliling(self): # rumus yang digunakan untuk menghitung keliling persegi
        return 4 * self.sisi