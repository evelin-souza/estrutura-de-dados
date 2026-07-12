#Arvore
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

class Arvore:
    def __init__(self):
        self.raiz = None

    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir_recursivo(self.raiz, valor)

    def _inserir_recursivo(self, no, valor):
        if valor < no.valor:
            if no.esquerda is None:
                no.esquerda = No(valor)
            else:
                self._inserir_recursivo(no.esquerda, valor)
        else:
            if no.direita is None:
                no.direita = No(valor)
            else:
                self._inserir_recursivo(no.direita, valor)

    def em_ordem(self):
        self._em_ordem_recursivo(self.raiz)

    def _em_ordem_recursivo(self, no):
        if no is not None:
            self._em_ordem_recursivo(no.esquerda)
            print(no.valor)
            self._em_ordem_recursivo(no.direita)
#Exemplo de uso
if __name__ == "__main__":
    arvore = Arvore()
    arvore.inserir(5)
    arvore.inserir(3)
    arvore.inserir(7)
    arvore.inserir(2)
    arvore.inserir(4)
    arvore.inserir(6)
    arvore.inserir(8)

    print("Em ordem:")
    arvore.em_ordem()

