#Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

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

#Exemplo de uso
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Array original:", arr)
    sorted_arr = merge_sort(arr)
    print("Array ordenado:", sorted_arr)
