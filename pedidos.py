from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from productos import Producto, GestorProductos
from inventario import GestorInventario


@dataclass
class ItemPedido:
    producto: Producto
    cantidad: int

    @property
    def subtotal(self) -> float:
        return self.producto.precio * self.cantidad


@dataclass
class Pedido:
    id_pedido: int
    cliente: str
    items: List[ItemPedido] = field(default_factory=list)
    estado: str = "Pendiente"
    fecha_hora: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self.items)


class GestorPedidos:
    def __init__(self, gestor_productos: GestorProductos, gestor_inventario: GestorInventario):
        self.gestor_productos = gestor_productos
        self.gestor_inventario = gestor_inventario
        self._pedidos: List[Pedido] = []
        self._consecutivo = 1

    def crear_y_confirmar_pedido(
        self, cliente: str, solicitudes: List[tuple], monto_recibido: float = 0.0
    ) -> dict:
        if not solicitudes:
            raise ValueError("El pedido debe contener al menos un producto.")

        items_validados: List[ItemPedido] = []
        for codigo, cantidad in solicitudes:
            producto = self.gestor_productos.obtener_producto(codigo)
            if not producto:
                raise KeyError(f"El producto {codigo} no existe en el catálogo.")
            if cantidad <= 0:
                raise ValueError("La cantidad solicitada debe ser mayor a cero.")
            if not self.gestor_inventario.verificar_disponibilidad(codigo, cantidad):
                disp = self.gestor_inventario.consultar_stock(codigo)
                raise ValueError(
                    f"Stock insuficiente para '{producto.nombre}'. Disponible: {disp} uds."
                )
            items_validados.append(ItemPedido(producto=producto, cantidad=cantidad))

        # Descuento atómico tras validar todos los ítems
        for item in items_validados:
            self.gestor_inventario.descontar_stock(item.producto.codigo, item.cantidad)

        pedido = Pedido(
            id_pedido=self._consecutivo,
            cliente=cliente.strip() if cliente.strip() else "Cliente Mostrador",
            items=items_validados,
            estado="Completado",
        )
        self._consecutivo += 1
        self._pedidos.append(pedido)

        devuelta = 0.0
        if monto_recibido > 0:
            if monto_recibido < pedido.total:
                raise ValueError("El monto recibido es menor al total del pedido.")
            devuelta = monto_recibido - pedido.total

        return {"pedido": pedido, "total": pedido.total, "devuelta": devuelta}

    def listar_pedidos(self) -> List[Pedido]:
        return list(self._pedidos)
