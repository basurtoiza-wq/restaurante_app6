from modelos.producto import Producto

# Clase hija Platillo

class Platillo(Producto):

    def __init__(self, nombre, precio, disponible, calorias):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias

    # Polimorfismo
    def mostrar_informacion(self):
        print(" PLATILLO ")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: ${self.obtener_precio()}")
        print(f"Calorías: {self.calorias}")
        print(f"Disponible: {self.disponible}")
        print()