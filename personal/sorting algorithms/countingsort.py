def countingsort(arr, max):
    k = max + 1
    c = [0] * k
    b = [0] * 10

    for i in range(0, 10, 1):
        c[arr[i]] += 1

    for i in range(1, k, 1):
        c[i] = c[i] + c[i - 1]

    for i in range(9, -1, -1):
        b[c[arr[i]] - 1] = arr[i]
        c[arr[i]] -= 1

    return b


arr = [4, 2, 3, 4, 1, 2, 5, 4, 2, 3]
arr = countingsort(arr, 5)
print(arr)
