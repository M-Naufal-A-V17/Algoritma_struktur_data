# Stack Single
tumpukan = []
tumpukan.append("kardus")
tumpukan.append("botol")
tumpukan.append("buku")
print("Stack sebelum pop:", tumpukan)
print("Pop stack:", tumpukan.pop())
print("Stack setelah pop:", tumpukan)

# Stack Double
size = 6
dual = [None] * size
t1 = -1
t2 = size

t1 += 1
dual[t1] = "A1"

t2 -= 1
dual[t2] = "B1"

print("Double stack:", dual)
