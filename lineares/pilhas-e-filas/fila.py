#Pilhas e filas
#Pilha: LIFO (Last In, First Out)
#Fila: FIFO (First In, First Out)
class Fila:
    def __init__(self):
        self.itens = []

    def enfileirar(self, item):
        self.itens.append(item)

    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0)
        else:
            raise IndexError("A fila está vazia")

    def esta_vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)

    def frente(self):
        if not self.esta_vazia():
            return self.itens[0]
        else:
            raise IndexError("A fila está vazia")
#Exemplo de uso
if __name__ == "__main__":
    fila = Fila()
    fila.enfileirar(1)
    fila.enfileirar(2)
    fila.enfileirar(3)
    print("Frente da fila:", fila.frente())
    print("Tamanho da fila:", fila.tamanho())
    print("Desenfileirando:", fila.desenfileirar())
    print("Frente da fila após desenfileirar:", fila.frente())