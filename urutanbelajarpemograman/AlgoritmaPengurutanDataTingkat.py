#Shell Short
data = [9, 8, 3, 7, 5, 6]

gap = len(data)//2
while gap > 0:
    for i in range(gap, len(data)):
        temp = data[i]
        j = i
        while j >= gap and data[j-gap] > temp:
            data[j] = data[j-gap]
            j -= gap
        data[j] = temp
    gap //= 2

print(data)

#merge short
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    hasil = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            hasil.append(left[i])
            i += 1
        else:
            hasil.append(right[j])
            j += 1
    
    hasil.extend(left[i:])
    hasil.extend(right[j:])
    return hasil

print(merge_sort([5,2,9,1]))

#quict sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    
    kiri = [x for x in arr[1:] if x < pivot]
    kanan = [x for x in arr[1:] if x >= pivot]
    
    return quick_sort(kiri) + [pivot] + quick_sort(kanan)

print(quick_sort([5,2,9,1]))

