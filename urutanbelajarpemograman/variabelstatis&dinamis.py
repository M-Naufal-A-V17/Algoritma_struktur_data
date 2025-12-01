#Dinamis
x = 10
x = "Hallo"  # berubah tipe
print(x)

#Statis
class Contoh:
    counter = 0  # variabel statis

c1 = Contoh()
c2 = Contoh()
Contoh.counter += 1
print(Contoh.counter)
