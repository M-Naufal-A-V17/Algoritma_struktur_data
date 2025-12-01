#Bubble sorting
data = [5, 2, 9, 1]

for i in range(len(data)):
    for j in range(0, len(data)-i-1):
        if data[j] > data[j+1]:
            data[j], data[j+1] = data[j+1], data[j]

print(data)

#Selection Sort
data = [5, 2, 9, 1]

for i in range(len(data)):
    min_i = i
    for j in range(i+1, len(data)):
        if data[j] < data[min_i]:
            min_i = j
    data[i], data[min_i] = data[min_i], data[i]

print(data)

#Insertion Sort
data = [5, 2, 9, 1]

for i in range(1, len(data)):
    key = data[i]
    j = i - 1
    while j >= 0 and data[j] > key:
        data[j+1] = data[j]
        j -= 1
    data[j+1] = key

print(data)
