import unittest
from productos import Producto, GestorProductos


class TestProductos(unittest.TestCase):
    def setUp(self):
        self.gestor = GestorProductos()

    def test_registro_producto_valido(self):
        prod = Producto("PAN-01", "Pan de Bono", "Panadería", 2500)
        self.gestor.registrar_producto(prod)
        self.assertEqual(self.gestor.obtener_producto("PAN-01").nombre, "Pan de Bono")

    def test_rechaza_precio_invalido(self):
        with self.assertRaises(ValueError):
            Producto("PAN-99", "Pan Inválido", "Panadería", 0)

    def test_rechaza_codigo_duplicado(self):
        self.gestor.registrar_producto(Producto("PAN-01", "Pan de Bono", "Panadería", 2500))
        with self.assertRaises(ValueError):
            self.gestor.registrar_producto(Producto("PAN-01", "Otro Pan", "Panadería", 3000))

    def test_actualizar_precio_producto(self):
        self.gestor.registrar_producto(Producto("PAN-01", "Pan de Bono", "Panadería", 2500))
        self.gestor.actualizar_precio("PAN-01", 2800)
        self.assertEqual(self.gestor.obtener_producto("PAN-01").precio, 2800)


if __name__ == "__main__":
    unittest.main()
