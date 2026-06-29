# Sistema Restaurante - Programación Orientada a Objetos

## Nombre del estudiante

Christian Vladimir Batioja Plaza

## Descripción del sistema

Este proyecto corresponde a un sistema básico de gestión de productos de un restaurante desarrollado en Python utilizando Programación Orientada a Objetos. El sistema permite registrar platillos y bebidas, almacenarlos en una lista y mostrar su información en consola.

## Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

## Relación de herencia

La clase **Producto** es la clase padre del sistema.

De ella heredan las clases:

- Platillo
- Bebida

Estas reutilizan los atributos y métodos de Producto mediante el uso de `super()`.

## Encapsulación

Se encapsuló el atributo **precio** utilizando `__precio`.

Para acceder y modificar este atributo se emplean los métodos:

- `obtener_precio()`
- `cambiar_precio()`

Además, el método `cambiar_precio()` valida que el nuevo precio sea mayor que cero.

## Polimorfismo

El método `mostrar_informacion()` fue sobrescrito en las clases Platillo y Bebida.

La clase Restaurante recorre una lista de productos y ejecuta este método, mostrando información diferente según el tipo de objeto.

## Reflexión

La Programación Orientada a Objetos facilita la organización del código mediante clases y objetos. La herencia evita repetir código, la encapsulación protege la información importante y el polimorfismo permite reutilizar métodos adaptándolos a diferentes clases, haciendo que los programas sean más ordenados, reutilizables y fáciles de mantener.