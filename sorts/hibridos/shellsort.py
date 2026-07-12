#Shell sort
#O Shell Sort é uma extensão do Insertion Sort que permite a troca de itens distantes. 
# Ele começa comparando elementos que estão a uma certa distância (gap) um do outro, 
# e depois reduz essa distância gradualmente até que seja 1, 
# momento em que o algoritmo se torna um Insertion Sort tradicional.
def shell_sort(arr):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2
    return arr
#Exemplo de uso
if __name__ == "__main__":
    arr = [12, 34, 54, 2, 3]
    print("Array original:", arr)
    sorted_arr = shell_sort(arr)
    print("Array ordenado:", sorted_arr)
    