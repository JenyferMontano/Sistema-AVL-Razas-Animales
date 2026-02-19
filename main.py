#Codigo Proyecto 2, Animales ordenados por raza, main.py
from AVL import AVL

def menu():
    arbol = AVL()
    raiz = None

    while True:
        print("\nSistema de Animales (Ordenados por raza)")
        print("1. Agregar un animal")
        print("2. Modificar un animal")
        print("3. Eliminar un animal")
        print("4. Mostrar animales (PreOrden)")
        print("5. Mostrar animales (InOrden)")
        print("6. Mostrar animales (PostOrden)")
        print("7. Buscar un animal")
        print("8. Salir")

        opcion = input("Elige una opción: ")

        if opcion == '1':
            raza = input("Ingrese la raza del animal: ")
            raiz = arbol.insertar(raiz, raza)
        elif opcion == '2':
            antigua_raza = input("Ingrese la raza del animal a modificar: ")
            nueva_raza = input("Ingrese la nueva raza: ")
            raiz = arbol.modificar(raiz, antigua_raza, nueva_raza)
        elif opcion == '3':
            raza = input("Ingrese la raza del animal a eliminar: ")
            raiz = arbol.eliminar(raiz, raza)
        elif opcion == '4':
            print("Recorrido en PreOrden:")
            arbol.mostrar_en_preorden(raiz)
            print()
        elif opcion == '5':
            print("Recorrido en InOrden:")
            arbol.mostrar_en_inorden(raiz)
            print()
        elif opcion == '6':
            print("Recorrido en PostOrden:")
            arbol.mostrar_en_postorden(raiz)
            print()
        elif opcion == '7':
            raza = input("Ingrese la raza del animal a buscar: ")
            encontrado = arbol.buscar(raiz, raza)
            if encontrado:
                print(f"La raza '{raza}' fue encontrada en el árbol.")
            else:
                print(f"La raza '{raza}' no se encuentra en el árbol.")
        elif opcion == '8':
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
