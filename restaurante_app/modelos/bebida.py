# Importamos la clase padre
from modelos.producto import Producto

# Clase hija Bebida
class Bebida(Producto):
    def __init__(self, nombre, precio, disponible, volumen_ml):
        # Reutilizamos el constructor de la clase padre
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):
        print("===== BEBIDA =====")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Disponible: {self.disponible}")
        print(f"Volumen: {self.volumen_ml} ml")
        print()