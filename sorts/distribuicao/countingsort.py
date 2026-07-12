#Counting sort
def counting_sort(arr):
    if not arr:
        return arr

    max_val = max(arr)
    min_val = min(arr)
    range_val = max_val - min_val + 1

    count = [0] * range_val

    for num in arr:
        count[num - min_val] += 1

    sorted_arr = []
    for i in range(range_val):
        sorted_arr.extend([i + min_val] * count[i])

    return sorted_arr

#Exemplo de uso
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Array original:", arr)
    sorted_arr = counting_sort(arr)
    print("Array ordenado:", sorted_arr)
