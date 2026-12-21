def quickselect(l, r, k, arr):
    if l == r:
        return arr[l]
    p = medianOfMedian(l, r, arr)
    m = partition(l, r, p, arr)
    k1 = m - l + 1
    if k == k1:
        return arr[m]
    if k < k1:
        return quickselect(l, m - 1, k, arr)
    return quickselect(m + 1, r, k - k1, arr)


def medianOfMedian(l, r, arr):
    brr = []
    for i in range(l, r + 1, 5):
        brr.append(median(i, min(i + 4, r), arr))
    if len(brr) > 5:
        k = (len(brr) + 1) // 2
        value = quickselect(0, len(brr) - 1, k, brr)
    else:
        value = median(0, len(brr) - 1, brr)

    for i in range(l, r + 1):
        if arr[i] == value:
            return i


def median(l, r, arr):

    if r - l + 1 <= 2:
        return min(arr[l], arr[r])
    a, e, shift = (
        (float("-inf"), float("inf"), 0)
        if r - l + 1 == 3
        else (float("-inf"), arr[r], 0)
        if r - l + 1 == 4
        else (min(arr[l], arr[l + 1]), arr[r], 1)
    )

    b = l + 1 if arr[l] == a else l
    c, d = (
        (l + 1 + shift, l + 2 + shift)
        if arr[l + 1 + shift] <= arr[l + 2 + shift]
        else (l + 2 + shift, l + 1 + shift)
    )

    if shift and a > arr[c]:
        if a > arr[d]:
            c, d = (d, l + 1) if b == l else (d, l)
        else:
            c = l + 1 if b == l else l

    if e <= arr[b]:
        if e <= arr[c]:
            if arr[b] <= arr[c]:
                return arr[b]
            return arr[c]
        if e <= arr[d]:
            return arr[r]
        return arr[d]
    if arr[b] <= arr[c]:
        if e <= arr[c]:
            return arr[r]
        return arr[c]
    if arr[d] <= arr[b]:
        return arr[d]
    return arr[b]


def partition(l, r, p, arr):
    arr[p], arr[r] = arr[r], arr[p]
    P = arr[r]
    i = l - 1
    j = l

    while j < r:
        if arr[j] <= P:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
        j += 1
    arr[i + 1], arr[r] = arr[r], arr[i + 1]

    return i + 1
