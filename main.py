import tkinter as tk
from productos import Producto, GestorProductos
from inventario import GestorInventario
from pedidos import GestorPedidos
from interfaz import PanControlApp


def inicializar_datos_demo():
    gestor_prod = GestorProductos()
    gestor_inv = GestorInventario()

    catalogo_inicial = [
        ("PAN-01", "Pan de Bono Tradicional", "Panadería Caliente", 2500, 24),
        ("PAN-02", "Croissant de Mantequilla", "Hojaldres", 3800, 15),
        ("PAN-03", "Pan Francés Artesanal", "Panadería Salada", 3000, 18),
        ("PAN-04", "Almojábana Pamplonesa", "Típicos", 2800, 12),
        ("PAN-05", "Torta de Chocolate (Porción)", "Repostería", 5500, 5),
    ]

    for codigo, nombre, categoria, precio, stock in catalogo_inicial:
        gestor_prod.registrar_producto(Producto(codigo, nombre, categoria, precio))
        gestor_inv.registrar_stock_inicial(codigo, stock)

    gestor_ped = GestorPedidos(gestor_prod, gestor_inv)
    return gestor_prod, gestor_inv, gestor_ped


def main():
    gestor_prod, gestor_inv, gestor_ped = inicializar_datos_demo()
    root = tk.Tk()
    PanControlApp(root, gestor_prod, gestor_inv, gestor_ped)
    root.mainloop()


if __name__ == "__main__":
    main()
