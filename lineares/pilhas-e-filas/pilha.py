#Pilhas e filas
#Pilha: LIFO (Last In, First Out)
#Fila: FIFO (First In, First Out)
class Pilha:
    def __init__(self):
        self.itens = []

    def empilhar(self, item):
        self.itens.append(item)

    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        else:
            raise IndexError("A pilha está vazia")

    def esta_vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)

    def topo(self):
        if not self.esta_vazia():
            return self.itens[-1]
        else:
            raise IndexError("A pilha está vazia")
#Exemplo de uso
if __name__ == "__main__":
    pilha = Pilha()
    pilha.empilhar(1)
    pilha.empilhar(2)
    pilha.empilhar(3)
    print("Topo da pilha:", pilha.topo())
    print("Tamanho da pilha:", pilha.tamanho())
    print("Desempilhando:", pilha.desempilhar())
    print("Topo da pilha após desempilhar:", pilha.topo())