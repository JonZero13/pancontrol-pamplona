import unittest
from productos import Producto, GestorProductos
from inventario import GestorInventario
from pedidos import GestorPedidos


class TestPedidos(unittest.TestCase):
    def setUp(self):
        self.prod = GestorProductos()
        self.inv = GestorInventario()
        self.prod.registrar_producto(Producto("PAN-01", "Pan de Bono", "Panadería", 2500))
        self.prod.registrar_producto(Producto("PAN-02", "Croissant", "Hojaldres", 3500))
        self.inv.registrar_stock_inicial("PAN-01", 10)
        self.inv.registrar_stock_inicial("PAN-02", 5)
        self.pedidos = GestorPedidos(self.prod, self.inv)

    def test_confirmar_pedido_calcula_total_y_descuenta_stock(self):
        res = self.pedidos.crear_y_confirmar_pedido(
            cliente="Carlos", solicitudes=[("PAN-01", 2), ("PAN-02", 1)], monto_recibido=10000
        )
        self.assertEqual(res["total"], 8500)
        self.assertEqual(res["devuelta"], 1500)
        self.assertEqual(self.inv.consultar_stock("PAN-01"), 8)
        self.assertEqual(self.inv.consultar_stock("PAN-02"), 4)

    def test_rechaza_pedido_vacio(self):
        with self.assertRaises(ValueError):
            self.pedidos.crear_y_confirmar_pedido(cliente="Ana", solicitudes=[])

    def test_rollback_si_segundo_item_no_tiene_stock(self):
        with self.assertRaises(ValueError):
            self.pedidos.crear_y_confirmar_pedido(
                cliente="Luis", solicitudes=[("PAN-01", 2), ("PAN-02", 20)]
            )
        # PAN-01 no debe haberse descontado porque falló la validación previa
        self.assertEqual(self.inv.consultar_stock("PAN-01"), 10)

    def test_rechaza_pago_insuficiente(self):
        with self.assertRaises(ValueError):
            self.pedidos.crear_y_confirmar_pedido(
                cliente="Sofía", solicitudes=[("PAN-01", 2)], monto_recibido=3000
            )


if __name__ == "__main__":
    unittest.main()
