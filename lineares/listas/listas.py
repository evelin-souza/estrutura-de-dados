#Lista
class Lista:
    def __init__(self):
        self.itens = []

    def adicionar(self, item):
        self.itens.append(item)

    def remover(self, item):
        self.itens.remove(item)

    def esta_vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)

    def __str__(self):
        return str(self.itens)
#Exemplo de uso
if __name__ == "__main__":
    lista = Lista()
    lista.adicionar(1)
    lista.adicionar(2)
    lista.adicionar(3)
    print("Lista:", lista)
    print("Tamanho da lista:", lista.tamanho())
    lista.remover(2)
    print("Lista após remover 2:", lista)