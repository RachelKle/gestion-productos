import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "productos.db"


def conectar():
    return sqlite3.connect(DB_PATH)


def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )
        """
    )
    conexion.commit()
    conexion.close()


def agregar_producto(nombre, precio, stock):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        """
        INSERT INTO productos(nombre, precio, stock)
        VALUES(?, ?, ?)
        """,
        (nombre, precio, stock),
    )
    conexion.commit()
    conexion.close()


def mostrar_productos():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    print("\nLISTA DE PRODUCTOS\n")
    for producto in productos:
        print(producto)
    conexion.close()
    return productos


def buscar_producto(nombre):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        """
        SELECT * FROM productos
        WHERE nombre LIKE ?
        """,
        ("%" + nombre + "%",),
    )
    resultados = cursor.fetchall()
    for producto in resultados:
        print(producto)
    conexion.close()
    return resultados


def actualizar_producto(id_producto, precio, stock):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        """
        UPDATE productos
        SET precio = ?, stock = ?
        WHERE id = ?
        """,
        (precio, stock, id_producto),
    )
    conexion.commit()
    conexion.close()


def eliminar_producto(id_producto):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        """
        DELETE FROM productos
        WHERE id = ?
        """,
        (id_producto,),
    )
    conexion.commit()
    conexion.close()
