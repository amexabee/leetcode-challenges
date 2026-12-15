import math


def bucketsort(arr):
    b = []
    for i in range(0, 30, 1):
        b.append([])

    for i in range(0, 30, 1):
        index = math.ceil(arr[i] * 10) - 1
        b[index].append(arr[i])

    for i in range(0, 30, 1):
        b[i] = mergesort(b[i], 0, len(b[i]) - 1)

    print(b)


def mergesort(arr, i, j):
    if i > j:
        return arr
    if i == j:
        val = arr[i]
        return [val]
    m = (i + j) // 2
    left = mergesort(arr, i, m)
    right = mergesort(arr, m + 1, j)
    return merge(left, right)


def merge(left, right):
    arr = []
    i = j = 0
    while i < len(left) or j < len(right):
        if j >= len(right) or (i < len(left) and left[i] <= right[j]):
            arr.append(left[i])
            i += 1
        else:
            arr.append(right[j])
            j += 1
    return arr


arr = [0.73, 0.12, 0.95, 0.41, 0.68, 0.03, 0.87, 0.56, 0.29, 1.00, 0.34, 0.78, 0.21, 0.64, 0.09, 0.92, 0.47, 0.15, 0.83, 0.52, 0.06, 0.71, 0.38, 0.99, 0.25, 0.59, 0.18, 0.86, 0.43, 0.67]
bucketsort(arr)
