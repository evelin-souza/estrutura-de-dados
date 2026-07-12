#Hash Table 
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        if self.table[index] is None:
            self.table[index] = [(key, value)]
        else:
            for i, (k, v) in enumerate(self.table[index]):
                if k == key:
                    self.table[index][i] = (key, value)
                    return
            self.table[index].append((key, value))

    def search(self, key):
        index = self.hash_function(key)
        if self.table[index] is not None:
            for k, v in self.table[index]:
                if k == key:
                    return v
        return None

    def delete(self, key):
        index = self.hash_function(key)
        if self.table[index] is not None:
            for i, (k, v) in enumerate(self.table[index]):
                if k == key:
                    del self.table[index][i]
                    return True
        return False
#Exemplo de uso
if __name__ == "__main__":
    hash_table = HashTable(10)
    hash_table.insert("chave1", "valor1")
    hash_table.insert("chave2", "valor2")
    print("Valor para chave1:", hash_table.search("chave1"))
    print("Valor para chave2:", hash_table.search("chave2"))
    hash_table.delete("chave1")
    print("Valor para chave1 após exclusão:", hash_table.search("chave1"))
    print("Valor para chave2 após exclusão:", hash_table.search("chave2"))

