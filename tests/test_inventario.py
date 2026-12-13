import unittest
from inventario import GestorInventario


class TestInventario(unittest.TestCase):
    def setUp(self):
        self.inv = GestorInventario()
        self.inv.registrar_stock_inicial("PAN-01", 10)

    def test_verificar_disponibilidad_suficiente(self):
        self.assertTrue(self.inv.verificar_disponibilidad("PAN-01", 6))

    def test_descuento_atomico_stock(self):
        restante = self.inv.descontar_stock("PAN-01", 4)
        self.assertEqual(restante, 6)
        self.assertEqual(self.inv.consultar_stock("PAN-01"), 6)

    def test_bloquea_descuento_mayor_al_stock(self):
        with self.assertRaises(ValueError):
            self.inv.descontar_stock("PAN-01", 15)
        self.assertEqual(self.inv.consultar_stock("PAN-01"), 10)

    def test_alerta_stock_bajo(self):
        self.inv.descontar_stock("PAN-01", 6)  # Quedan 4 (<= 5)
        self.assertIn("PAN-01", self.inv.obtener_alertas_stock_bajo())


if __name__ == "__main__":
    unittest.main()
