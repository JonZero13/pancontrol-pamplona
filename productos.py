from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Producto:
    codigo: str
    nombre: str
    categoria: str
    precio: float

    def __post_init__(self):
        if not self.codigo or not self.codigo.strip():
            raise ValueError("El código del producto no puede estar vacío.")
        if not self.nombre or not self.nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if self.precio <= 0:
            raise ValueError("El precio del producto debe ser mayor a $0 COP.")


class GestorProductos:
    def __init__(self):
        self._productos: Dict[str, Producto] = {}

    def registrar_producto(self, producto: Producto) -> None:
        if producto.codigo in self._productos:
            raise ValueError(f"Ya existe un producto con el código {producto.codigo}.")
        self._productos[producto.codigo] = producto

    def obtener_producto(self, codigo: str) -> Optional[Producto]:
        return self._productos.get(codigo)

    def listar_productos(self) -> List[Producto]:
        return list(self._productos.values())

    def actualizar_precio(self, codigo: str, nuevo_precio: float) -> None:
        if nuevo_precio <= 0:
            raise ValueError("El nuevo precio debe ser mayor a $0 COP.")
        producto = self.obtener_producto(codigo)
        if not producto:
            raise KeyError(f"Producto {codigo} no encontrado.")
        producto.precio = nuevo_precio
