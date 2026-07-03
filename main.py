from database import agregar_producto, actualizar_producto, buscar_producto, crear_tabla, eliminar_producto, mostrar_productos


def leer_numero(texto, tipo_dato):
    while True:
        try:
            return tipo_dato(input(texto))
        except ValueError:
            print("Valor inválido. Intente nuevamente.")


def main():
    crear_tabla()

    while True:
        print("""========= MENÚ =========
1- Agregar producto
2- Mostrar productos
3- Buscar producto
4- Actualizar producto
5- Eliminar producto
6- Salir
========================""")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            precio = leer_numero("Precio: ", float)
            stock = leer_numero("Stock: ", int)
            agregar_producto(nombre, precio, stock)
            print("Producto agregado.")
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            nombre = input("Nombre del producto: ")
            resultados = buscar_producto(nombre)
            if not resultados:
                print("No se encontraron productos.")
        elif opcion == "4":
            id_producto = leer_numero("ID: ", int)
            precio = leer_numero("Nuevo precio: ", float)
            stock = leer_numero("Nuevo stock: ", int)
            actualizar_producto(id_producto, precio, stock)
            print("Producto actualizado.")
        elif opcion == "5":
            id_producto = leer_numero("ID del producto: ", int)
            eliminar_producto(id_producto)
            print("Producto eliminado.")
        elif opcion == "6":
            print("Hasta luego.")
            break
        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()
