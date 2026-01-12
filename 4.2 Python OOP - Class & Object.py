
''' class Cat:
    #
    Ini adalah Class untuk membuat objek kucing
    Melalui kelas ini kita bisa bisa mendefinisikan nama dan juga tipe dari kucing yang dibuat
    #

    spesies = "Kucing"

    def __init__(self, nama, tipe):
        self.nama = nama
        self.tipe = tipe

    def run(self, speed):
        print(f"kucing {self.nama} berlari dengan {speed}...")

    def play(self):
        print(f"Kucing {self.nama} bermain dengan kucing lainnya...")

    def eat(self):
        pass

#Membuat objek
kinako = Cat(nama="Kinako", tipe="Anggora")
minto = Cat(nama="Minto", tipe="Persia")

print(kinako.nama)
print(minto.tipe)
print(f"Kinako adalah seekor {kinako.__class__.spesies}")
print(f"{kinako.nama} merupakan kucing jenis {kinako.tipe}")
print(f"{minto.nama} merupakan kucing jenis {minto.tipe}")
#Menmanggil method
kinako.run("cepat")
kinako.play()
minto.play()

print(kinako.__doc__)

#Menghapus
del kinako.tipe

print(kinako.tipe)
'''

class Employee:
    '''
    Ini adalah class untuk memanipulasi data employee
    Melalui kelas ini kita bisa memanipulasi data yang ada seperti baca, hapus dan tambah
    '''

    def __init__(self, lokasi_file):

        self.data_employee = open(f'{lokasi_file}', mode='r', encoding='utf-8')
        self.data_per_sesi = 10

    def baca_data(self):

        self.data_employee = self.data_employee[:self.data_per_sesi]
        return self.data_employee