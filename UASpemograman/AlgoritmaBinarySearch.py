def binary_search(arr, x):
    l, r = 0, len(arr)-1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            l = mid+1
        else:
            r = mid-1
    return -1

def interpolation_search(arr, x):
    low, high = 0, len(arr)-1
    while low <= high and x >= arr[low] and x <= arr[high]:
        pos = low + ((x-arr[low])*(high-low)) // (arr[high]-arr[low])
        if arr[pos] == x:
            return pos
        elif arr[pos] < x:
            low = pos+1
        else:
            high = pos-1
    return -1

data = list(map(int, input("Masukkan data terurut (pisah spasi): ").split()))
cari = int(input("Angka yang dicari: "))

print("Binary Search:", binary_search(data, cari))
print("Interpolation Search:", interpolation_search(data, cari))
