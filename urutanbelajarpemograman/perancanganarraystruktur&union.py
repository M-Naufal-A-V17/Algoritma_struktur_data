class Barang:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

daftar = [
    Barang("Buku", 5000),
    Barang("Pensil", 2000)
]

for b in daftar:
    print(b.nama, b.harga)
