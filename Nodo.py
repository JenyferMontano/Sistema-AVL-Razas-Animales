#Codigo Proyecto 2, Animales ordenados por raza, Nodo.py
class Nodo:
    def __init__(self, raza):
        self.raza = raza  # La raza del animal
        self.izquierdo = None  # Hijo izquierdo
        self.derecho = None  # Hijo derecho
        self.altura = 1  # Altura del nodo para balanceo AVL
