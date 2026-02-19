#Codigo Proyecto 2, Animales ordenados por raza, AVL.py
from Nodo import Nodo

class AVL:
    def obtener_altura(self, nodo):
        if not nodo:
            return 0
        return nodo.altura

    def obtener_balance(self, nodo):
        if not nodo:
            return 0
        return self.obtener_altura(nodo.izquierdo) - self.obtener_altura(nodo.derecho)

    def rotacion_derecha(self, y):
        x = y.izquierdo
        T2 = x.derecho
        x.derecho = y
        y.izquierdo = T2
        y.altura = max(self.obtener_altura(y.izquierdo), self.obtener_altura(y.derecho)) + 1
        x.altura = max(self.obtener_altura(x.izquierdo), self.obtener_altura(x.derecho)) + 1
        return x

    def rotacion_izquierda(self, x):
        y = x.derecho
        T2 = y.izquierdo
        y.izquierdo = x
        x.derecho = T2
        x.altura = max(self.obtener_altura(x.izquierdo), self.obtener_altura(x.derecho)) + 1
        y.altura = max(self.obtener_altura(y.izquierdo), self.obtener_altura(y.derecho)) + 1
        return y

    def insertar(self, raiz, raza):
        if not raiz:
            return Nodo(raza)
        
        if raza < raiz.raza:
            raiz.izquierdo = self.insertar(raiz.izquierdo, raza)
        else:
            raiz.derecho = self.insertar(raiz.derecho, raza)

        raiz.altura = 1 + max(self.obtener_altura(raiz.izquierdo), self.obtener_altura(raiz.derecho))

        balance = self.obtener_balance(raiz)

        if balance > 1 and raza < raiz.izquierdo.raza:
            return self.rotacion_derecha(raiz)

        if balance < -1 and raza > raiz.derecho.raza:
            return self.rotacion_izquierda(raiz)

        if balance > 1 and raza > raiz.izquierdo.raza:
            raiz.izquierdo = self.rotacion_izquierda(raiz.izquierdo)
            return self.rotacion_derecha(raiz)

        if balance < -1 and raza < raiz.derecho.raza:
            raiz.derecho = self.rotacion_derecha(raiz.derecho)
            return self.rotacion_izquierda(raiz)

        return raiz

    def modificar(self, raiz, antigua_raza, nueva_raza):
    # Verificar si la raza antigua existe en el árbol
        if not self.buscar(raiz, antigua_raza):
            print(f"La raza '{antigua_raza}' no se encuentra en el árbol. No se puede modificar.")
            return raiz  # Retornar el árbol sin modificar
    
    # Si existe, proceder con la eliminación de la raza antigua e inserción de la nueva
        raiz = self.eliminar(raiz, antigua_raza)
        raiz = self.insertar(raiz, nueva_raza)
        print(f"Raza '{antigua_raza}' modificada a '{nueva_raza}'.")
        return raiz

    
    def buscar(self, raiz, raza):
        # Caso base: Si el nodo es None, no se encontró la raza
        if not raiz:
            return False
        
        # Si la raza es la misma que la del nodo actual
        if raiz.raza == raza:
            return True
        
        # Si la raza es menor, buscar en el subárbol izquierdo
        if raza < raiz.raza:
            return self.buscar(raiz.izquierdo, raza)
        
        # Si la raza es mayor, buscar en el subárbol derecho
        return self.buscar(raiz.derecho, raza)

    def eliminar(self, raiz, raza):
        if not raiz:
            return raiz

        if raza < raiz.raza:
            raiz.izquierdo = self.eliminar(raiz.izquierdo, raza)
        elif raza > raiz.raza:
            raiz.derecho = self.eliminar(raiz.derecho, raza)
        else:
            if not raiz.izquierdo:
                temp = raiz.derecho
                raiz = None
                return temp
            elif not raiz.derecho:
                temp = raiz.izquierdo
                raiz = None
                return temp

            temp = self.obtener_minimo(raiz.derecho)
            raiz.raza = temp.raza
            raiz.derecho = self.eliminar(raiz.derecho, temp.raza)

        if not raiz:
            return raiz

        raiz.altura = 1 + max(self.obtener_altura(raiz.izquierdo), self.obtener_altura(raiz.derecho))
        balance = self.obtener_balance(raiz)

        if balance > 1 and self.obtener_balance(raiz.izquierdo) >= 0:
            return self.rotacion_derecha(raiz)
        if balance > 1 and self.obtener_balance(raiz.izquierdo) < 0:
            raiz.izquierdo = self.rotacion_izquierda(raiz.izquierdo)
            return self.rotacion_derecha(raiz)
        if balance < -1 and self.obtener_balance(raiz.derecho) <= 0:
            return self.rotacion_izquierda(raiz)
        if balance < -1 and self.obtener_balance(raiz.derecho) > 0:
            raiz.derecho = self.rotacion_derecha(raiz.derecho)
            return self.rotacion_izquierda(raiz)

        return raiz

    def obtener_minimo(self, nodo):
        if nodo is None or nodo.izquierdo is None:
            return nodo
        return self.obtener_minimo(nodo.izquierdo)

    # Métodos de recorrido
    def mostrar_en_preorden(self, raiz):
        if not raiz:
            return
        print(f"{raiz.raza} ", end="")
        self.mostrar_en_preorden(raiz.izquierdo)
        self.mostrar_en_preorden(raiz.derecho)

    def mostrar_en_inorden(self, raiz):
        if not raiz:
            return
        self.mostrar_en_inorden(raiz.izquierdo)
        print(f"{raiz.raza} ", end="")
        self.mostrar_en_inorden(raiz.derecho)

    def mostrar_en_postorden(self, raiz):
        if not raiz:
            return
        self.mostrar_en_postorden(raiz.izquierdo)
        self.mostrar_en_postorden(raiz.derecho)
        print(f"{raiz.raza} ", end="")
