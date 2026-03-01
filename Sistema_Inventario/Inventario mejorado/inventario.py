# inventario.py
# Clase Inventario

import os
from producto import Producto

ARCHIVO = "inventario.txt"


class Inventario:
    def __init__(self):
        self.productos = {}   # Diccionario: ID → Producto
        self.ids = set()      # Set para IDs únicos
        self.cargar_desde_archivo()

    def agregar_producto(self, producto):
        if producto.get_id() in self.ids:
            print("⚠️ El ID ya existe.")
        else:
            self.productos[producto.get_id()] = producto
            self.ids.add(producto.get_id())
            self.guardar_en_archivo()
            print("✅ Producto agregado correctamente.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            self.ids.remove(id_producto)
            self.guardar_en_archivo()
            print("🗑️ Producto eliminado.")
        else:
            print("❌ Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad, precio):
        if id_producto in self.productos:
            self.productos[id_producto].set_cantidad(cantidad)
            self.productos[id_producto].set_precio(precio)
            self.guardar_en_archivo()
            print("🔄 Producto actualizado.")
        else:
            print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        encontrados = [
            p for p in self.productos.values()
            if nombre.lower() in p.get_nombre().lower()
        ]

        if encontrados:
            for p in encontrados:
                print(p)
        else:
            print("🔍 No se encontraron productos.")

    def mostrar_todos(self):
        if not self.productos:
            print("📭 Inventario vacío.")
        else:
            print("\n📦 INVENTARIO")
            print("-" * 40)
            for p in self.productos.values():
                print(p)
            print("-" * 40)

    def guardar_en_archivo(self):
        with open(ARCHIVO, "w") as f:
            for producto in self.productos.values():
                idp, nom, cant, prec = producto.to_tuple()
                f.write(f"{idp},{nom},{cant},{prec}\n")

    def cargar_desde_archivo(self):
        if not os.path.exists(ARCHIVO):
            open(ARCHIVO, "w").close()
            return

        with open(ARCHIVO, "r") as f:
            for linea in f:
                try:
                    idp, nom, cant, prec = linea.strip().split(",")
                    producto = Producto(idp, nom, int(cant), float(prec))
                    self.productos[idp] = producto
                    self.ids.add(idp)
                except ValueError:
                    pass