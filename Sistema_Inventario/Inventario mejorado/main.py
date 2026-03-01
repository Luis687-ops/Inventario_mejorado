# main.py
# Programa principal

from inventario import Inventario
from producto import Producto


def menu():
    print("\n===== SISTEMA DE INVENTARIO =====")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Mostrar inventario")
    print("6. Salir")


def main():
    inventario = Inventario()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                idp = input("ID: ")
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                inventario.agregar_producto(
                    Producto(idp, nombre, cantidad, precio)
                )

            elif opcion == "2":
                idp = input("ID del producto: ")
                inventario.eliminar_producto(idp)

            elif opcion == "3":
                idp = input("ID del producto: ")
                cantidad = int(input("Nueva cantidad: "))
                precio = float(input("Nuevo precio: "))
                inventario.actualizar_producto(idp, cantidad, precio)

            elif opcion == "4":
                nombre = input("Nombre a buscar: ")
                inventario.buscar_por_nombre(nombre)

            elif opcion == "5":
                inventario.mostrar_todos()

            elif opcion == "6":
                print("👋 Programa finalizado.")
                break

            else:
                print("⚠️ Opción inválida.")

        except ValueError:
            print("❌ Error: Ingrese datos válidos.")


if __name__ == "__main__":
    main()