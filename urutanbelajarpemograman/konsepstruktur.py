class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

m = Mahasiswa("Budi", "12345")
print(m.nama, m.nim)
