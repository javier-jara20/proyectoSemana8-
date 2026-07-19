# Restaurante App

## Autor

Javier Jaramillo

## Descripción

Este proyecto consiste en un sistema desarrollado en Python utilizando Programación Orientada a Objetos para administrar productos y clientes de un restaurante.

El programa permite registrar productos, bebidas y clientes mediante un menú interactivo desde la consola.

---

## Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py
```

---

## Responsabilidad de cada clase

### Producto

Representa un producto del restaurante.

### Bebida

Hereda de Producto y agrega información específica como tamaño y tipo de envase.

### Cliente

Representa la información de un cliente.

### Restaurante

Administra las listas de productos y clientes, además de realizar las validaciones correspondientes.

### main.py

Controla el menú interactivo y la comunicación con el usuario.

---

## Herencia

La clase Bebida hereda de Producto porque una bebida es un tipo de producto.

---

## Polimorfismo

Durante el listado de productos, todos los objetos utilizan el método mostrar_informacion().

Cada clase muestra su propia información sin utilizar condicionales para distinguir el tipo de objeto.

---

## Principios SOLID

### SRP (Responsabilidad Única)

Cada clase tiene una única responsabilidad.

### OCP (Abierto/Cerrado)

La clase Bebida amplía el comportamiento de Producto sin modificar su implementación.

### LSP (Sustitución de Liskov)

Una Bebida puede utilizarse como un Producto sin alterar el funcionamiento del sistema.

---

## Requisitos

- Python 3.10 o superior

---

## Ejecución

Desde la carpeta restaurante_app ejecutar:

```bash
python main.py
```

---

## Reflexión

Aplicar herencia y polimorfismo permite desarrollar sistemas más organizados, reutilizables y fáciles de mantener. Además, seguir principios SOLID favorece un diseño de software más limpio y escalable.