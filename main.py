from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos el restaurante
restaurante = Restaurante("Comedor El Almendro")

# Registramos algunos productos
producto1 = Producto("Seco de pollo", 3.50, "Plato fuerte")
producto2 = Producto("Jugo natural", 1.00, "Bebida")
producto3 = Producto("Bolón de verde", 2.00, "Desayuno")

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Registramos algunos clientes
cliente1 = Cliente("María López", "0991234567")
cliente2 = Cliente("Carlos Pérez", "0987654321")

restaurante.registrar_cliente(cliente1)
restaurante.registrar_cliente(cliente2)

# Mostramos la información
print(restaurante)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()