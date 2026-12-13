from typing import Dict, List


class GestorInventario:
    UMBRAL_STOCK_BAJO = 5

    def __init__(self):
        self._existencias: Dict[str, int] = {}

    def registrar_stock_inicial(self, codigo: str, cantidad: int) -> None:
        if cantidad < 0:
            raise ValueError("La cantidad inicial no puede ser negativa.")
        self._existencias[codigo] = cantidad

    def consultar_stock(self, codigo: str) -> int:
        return self._existencias.get(codigo, 0)

    def verificar_disponibilidad(self, codigo: str, cantidad_requerida: int) -> bool:
        if cantidad_requerida <= 0:
            return False
        return self.consultar_stock(codigo) >= cantidad_requerida

    def descontar_stock(self, codigo: str, cantidad: int) -> int:
        if cantidad <= 0:
            raise ValueError("La cantidad a descontar debe ser mayor a cero.")
        if not self.verificar_disponibilidad(codigo, cantidad):
            disponible = self.consultar_stock(codigo)
            raise ValueError(
                f"Stock insuficiente para {codigo}: disponible={disponible}, solicitado={cantidad}."
            )
        self._existencias[codigo] -= cantidad
        return self._existencias[codigo]

    def reponer_stock(self, codigo: str, cantidad: int) -> int:
        if cantidad <= 0:
            raise ValueError("La cantidad a reponer debe ser mayor a cero.")
        self._existencias[codigo] = self.consultar_stock(codigo) + cantidad
        return self._existencias[codigo]

    def obtener_alertas_stock_bajo(self) -> List[str]:
        return [
            codigo
            for codigo, cant in self._existencias.items()
            if cant <= self.UMBRAL_STOCK_BAJO
        ]
