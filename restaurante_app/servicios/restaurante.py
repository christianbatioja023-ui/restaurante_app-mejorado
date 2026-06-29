# Clase que administra los productos del restaurante
class Restaurante:
    def __init__(self):
        # Lista donde se almacenarán los productos
        self.productos = []

    # Agregar un producto a la lista
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Mostrar todos los productos registrados
    def mostrar_productos(self):
        print("========== PRODUCTOS DEL RESTAURANTE ==========\n")

        for producto in self.productos:
            producto.mostrar_informacion()