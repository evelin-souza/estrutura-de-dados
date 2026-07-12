#Selection sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

#Exemplo de uso
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Array original:", arr)
    sorted_arr = selection_sort(arr)
    print("Array ordenado:", sorted_arr)
