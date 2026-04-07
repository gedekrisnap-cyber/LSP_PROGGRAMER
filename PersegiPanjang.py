from BangunDatar import BangunDatar

class PersegiPanjang(BangunDatar):
     def _init_ (self):
          super(). _init_("PersegiPanjang")
    
     def hitungLuas(panjang:int,lebar:int): # rumus yang digunakan untuk menghitung luas persegi Panjang
          return panjang * lebar
     
     def hitungKeliling(panjang:int,lebar:int): # rumus yang digunakan untuk menghitung keliling persegi
          return (panjang + lebar) +(panjang + lebar)
     
          
     
