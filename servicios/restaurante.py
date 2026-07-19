"""
Clase Restaurante.
Administra los productos y clientes del sistema.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:

    def __init__(self):
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    # =======================
    # PRODUCTOS
    # =======================

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un producto si el código no existe."""

        for p in self.productos:
            if p.codigo == producto.codigo:
                return False

        self.productos.append(producto)
        return True

    def listar_productos(self) -> None:

        if not self.productos:
            print("\nNo existen productos registrados.")
            return

        print("\n========== PRODUCTOS ==========")

        # POLIMORFISMO
        for producto in self.productos:
            print(producto.mostrar_informacion())
            print("-" * 35)

    # =======================
    # CLIENTES
    # =======================

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registra un cliente si no existe la identificación."""

        for c in self.clientes:
            if c.identificacion == cliente.identificacion:
                return False

        self.clientes.append(cliente)
        return True

    def listar_clientes(self) -> None:

        if not self.clientes:
            print("\nNo existen clientes registrados.")
            return

        print("\n========== CLIENTES ==========")

        for cliente in self.clientes:
            print(cliente.mostrar_informacion())
            print("-" * 35)