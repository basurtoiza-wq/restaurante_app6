# Restaurante App

## Nombre del estudiante

 Gabriela Isabell Sanchez Basurto

## Descripción

Este proyecto implementa un sistema sencillo para administrar los productos de un restaurante utilizando Programación Orientada a Objetos en Python.

## Estructura

```
restaurante_app/
│
├── modelos/
├── servicios/
└── main.py
```

## Herencia

La clase padre es **Producto** y las clases hijas son:

- Platillo
- Bebida

Ambas reutilizan los atributos comunes mediante `super()`.

## Encapsulación

El atributo `__precio` está encapsulado.

Para acceder a él se utiliza:

- obtener_precio()

Para modificarlo:

- cambiar_precio()

Este método valida que el precio sea mayor que cero.

## Polimorfismo

Las clases Platillo y Bebida sobrescriben el método:

```
mostrar_informacion()
```

Cuando el restaurante recorre la lista de productos, cada objeto muestra información diferente según su tipo.

## Reflexión

La Programación Orientada a Objetos permite organizar mejor el código, reutilizar clases mediante la herencia, proteger datos importantes mediante la encapsulación y aplicar polimorfismo para que diferentes objetos respondan al mismo método de forma distinta.