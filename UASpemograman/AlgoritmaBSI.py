def bubble(x):
    for i in range(len(x)):
        for j in range(0, len(x)-i-1):
            if x[j] > x[j+1]:
                x[j], x[j+1] = x[j+1], x[j]
    return x

def selection(x):
    for i in range(len(x)):
        m = i
        for j in range(i+1, len(x)):
            if x[j] < x[m]:
                m = j
        x[i], x[m] = x[m], x[i]
    return x

def insertion(x):
    for i in range(1, len(x)):
        k = x[i]
        j = i - 1
        while j >= 0 and x[j] > k:
            x[j+1] = x[j]
            j -= 1
        x[j+1] = k
    return x

angka = list(map(int, input("Masukkan angka (pisah spasi): ").split()))
print("Bubble Sort:", bubble(angka.copy()))
print("Selection Sort:", selection(angka.copy()))
print("Insertion Sort:", insertion(angka.copy()))
