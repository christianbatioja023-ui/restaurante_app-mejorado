# Importamos las clases
from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Creamos el restaurante
restaurante = Restaurante()

# Creamos dos platillos
platillo1 = Platillo("Encebollado", 4.50, True, "Plato fuerte")
platillo2 = Platillo("Tarta de Chocolate", 3.00, True, "Postre")

# Creamos dos bebidas
bebida1 = Bebida("Jugo de Naranja", 2.00, True, 500)
bebida2 = Bebida("Agua Mineral", 1.50, True, 600)

# Agregamos los productos al restaurante
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)

# Probamos la encapsulación cambiando un precio
platillo1.cambiar_precio(5.00)

# Mostrar todos los productos
restaurante.mostrar_productos()