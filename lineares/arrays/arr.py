#Array
class Array:
    def __init__(self, tamanho):
        self.tamanho = tamanho
        self.itens = [None] * tamanho

    def inserir(self, indice, item):
        if 0 <= indice < self.tamanho:
            self.itens[indice] = item
        else:
            raise IndexError("Índice fora dos limites")

    def acessar(self, indice):
        if 0 <= indice < self.tamanho:
            return self.itens[indice]
        else:
            raise IndexError("Índice fora dos limites")

    def tamanho(self):
        return self.tamanho
#Exemplo de uso
if __name__ == "__main__":
    array = Array(5)
    array.inserir(0, 1)
    array.inserir(1, 2)
    array.inserir(2, 3)
    print("Elemento no índice 1:", array.acessar(1))
    print("Tamanho do array:", array.tamanho)