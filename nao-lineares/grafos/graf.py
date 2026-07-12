#Grafos
class Grafo:
    def __init__(self):
        self.adjacencia = {}

    def adicionar_vertice(self, vertice):
        if vertice not in self.adjacencia:
            self.adjacencia[vertice] = []

    def adicionar_aresta(self, vertice1, vertice2):
        self.adicionar_vertice(vertice1)
        self.adicionar_vertice(vertice2)
        self.adjacencia[vertice1].append(vertice2)
        self.adjacencia[vertice2].append(vertice1)

    def obter_vizinhos(self, vertice):
        return self.adjacencia.get(vertice, [])
#Exemplo de uso
if __name__ == "__main__":
    grafo = Grafo()
    grafo.adicionar_aresta("A", "B")
    grafo.adicionar_aresta("A", "C")
    grafo.adicionar_aresta("B", "D")
    print("Vizinhos de A:", grafo.obter_vizinhos("A"))
    print("Vizinhos de B:", grafo.obter_vizinhos("B"))
    print("Vizinhos de C:", grafo.obter_vizinhos("C"))
    print("Vizinhos de D:", grafo.obter_vizinhos("D"))

