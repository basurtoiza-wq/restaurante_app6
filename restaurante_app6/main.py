from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante()

# Crear platillos
platillo1 = Platillo("Hamburguesa", 6.50, True, 850)
platillo2 = Platillo("Pizza", 8.75, True, 1200)

# Crear bebidas
bebida1 = Bebida("Coca Cola", 2.00, True, 500)
bebida2 = Bebida("Jugo Natural", 3.25, True, 350)

# Agregar productos
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)

# Cambiar precio usando encapsulación
platillo1.cambiar_precio(7.00)

# Mostrar menú (Polimorfismo)
restaurante.mostrar_productos()