#Linear search
data = [5, 8, 2, 9]

cari = 8
for i in range(len(data)):
    if data[i] == cari:
        print("Ketemu di indeks", i)

#Binarry search
data = [1, 3, 5, 7, 9]
cari = 7

low, high = 0, len(data)-1
while low <= high:
    mid = (low + high)//2
    if data[mid] == cari:
        print("Ketemu di indeks", mid)
        break
    elif data[mid] < cari:
        low = mid + 1
    else:
        high = mid - 1
