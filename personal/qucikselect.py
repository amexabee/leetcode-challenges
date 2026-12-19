import random


def quicksort(l, r, k):
    if l == r:
        return arr[l]
    p = random.randint(l, r)
    m = partition(l, r, p)
    k1 = m - l + 1
    if k == k1:
        return arr[m]
    if k < k1:
        return quicksort(l, m - 1, k)
    return quicksort(m + 1, r, k - k1)


def partition(l, r, p):
    swap(p, r)
    P = arr[r]
    i = l - 1
    j = l

    while j < r:
        if arr[j] <= P:
            i += 1
            swap(i, j)
        j += 1
    swap(i + 1, r)

    return i + 1


def swap(x, y):
    temp = arr[x]
    arr[x] = arr[y]
    arr[y] = temp


arr = [12, 5, 23, 8, 41, 16, 3, 29, 14, 37]
print(quicksort(0, 9, 4))
