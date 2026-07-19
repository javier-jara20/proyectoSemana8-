from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def menu():

    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def main():

    restaurante = Restaurante()

    while True:

        menu()

        opcion = input("Seleccione una opción: ")

        # Registrar producto
        if opcion == "1":

            codigo = input("Código: ")
            nombre = input("Nombre: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))

            producto = Producto(
                codigo,
                nombre,
                categoria,
                precio
            )

            if restaurante.registrar_producto(producto):
                print("\nProducto registrado correctamente.")
            else:
                print("\nEse código ya existe.")

        # Registrar bebida
        elif opcion == "2":

            codigo = input("Código: ")
            nombre = input("Nombre: ")
            categoria = input("Categoría: ")
            precio = float(input("Precio: "))
            tamano = input("Tamaño: ")
            envase = input("Tipo de envase: ")

            bebida = Bebida(
                codigo,
                nombre,
                categoria,
                precio,
                tamano,
                envase
            )

            if restaurante.registrar_producto(bebida):
                print("\nBebida registrada correctamente.")
            else:
                print("\nEse código ya existe.")

        # Registrar cliente
        elif opcion == "3":

            identificacion = input("Identificación: ")
            nombre = input("Nombre: ")
            correo = input("Correo: ")

            cliente = Cliente(
                identificacion,
                nombre,
                correo
            )

            if restaurante.registrar_cliente(cliente):
                print("\nCliente registrado correctamente.")
            else:
                print("\nEse cliente ya existe.")

        # Listar productos
        elif opcion == "4":
            restaurante.listar_productos()

        # Listar clientes
        elif opcion == "5":
            restaurante.listar_clientes()

        # Salir
        elif opcion == "6":

            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción inválida.")


if __name__ == "__main__":
    main()