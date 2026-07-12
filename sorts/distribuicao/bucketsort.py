#Bucket Sort
def bucket_sort(arr, num_buckets):
    if not arr:
        return arr

    # Encontra o valor mínimo e máximo
    min_val = min(arr)
    max_val = max(arr)

    # Cria os baldes
    buckets = [[] for _ in range(num_buckets)]

    # Distribui os elementos nos baldes
    for x in arr:
        index = (x - min_val) * num_buckets // (max_val - min_val + 1)
        buckets[index].append(x)

    # Ordena cada balde e combina os resultados
    sorted_arr = []
    for bucket in buckets:
        bucket.sort()  # Usando o método sort() do Python
        sorted_arr.extend(bucket)

    return sorted_arr

# Exemplo de uso
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    num_buckets = 5
    print("Array original:", arr)
    sorted_arr = bucket_sort(arr, num_buckets)
    print("Array ordenado:", sorted_arr)
    