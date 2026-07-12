#Tim Sort
#O Tim Sort é um algoritmo de ordenação híbrido derivado do Merge Sort e do Insertion Sort.
# Ele é projetado para ser eficiente em uma variedade de cenários, especialmente quando os dados já estão parcialmente ordenados.

def merge(left, right):
    merged = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def tim_sort(arr):
    min_run = 32
    n = len(arr)

    # Sort individual subarrays of size min_run
    for i in range(0, n, min_run):
        arr[i:i + min_run] = sorted(arr[i:i + min_run])

    # Merge sorted subarrays
    size = min_run
    while size < n:
        for left in range(0, n, 2 * size):
            mid = left + size - 1
            right = min((left + 2 * size - 1), (n - 1))
            arr[left:right + 1] = merge(arr[left:mid + 1], arr[mid + 1:right + 1])
        size *= 2

    return arr
