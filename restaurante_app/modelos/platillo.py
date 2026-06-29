# Importamos la clase padre
from modelos.producto import Producto

# Clase hija Platillo
class Platillo(Producto):
    def __init__(self, nombre, precio, disponible, tipo_platillo):
        # Reutilizamos el constructor de la clase padre
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo

    # Sobrescribimos el método de la clase padre
    def mostrar_informacion(self):
        print("===== PLATILLO =====")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio():.2f}")
        print(f"Disponible: {self.disponible}")
        print(f"Tipo de platillo: {self.tipo_platillo}")
        print()