# PanControl Pamplona — MVP

Sistema de gestión de pedidos e inventario en memoria desarrollado en Python 3 y Tkinter para la asignatura **Ingeniería del Software I** (Universidad de Pamplona).

## Estructura del Proyecto
- `productos.py`: Gestión del catálogo de productos y validación de precios.
- `inventario.py`: Control de existencias, verificación de disponibilidad y alertas de stock bajo.
- `pedidos.py`: Procesamiento de ventas en mostrador con descuento atómico de inventario.
- `interfaz.py`: Interfaz gráfica de usuario (Tkinter).
- `main.py`: Punto de entrada de la aplicación con datos iniciales de demostración.
- `tests/`: Suite automatizada de 12 pruebas unitarias (`unittest`).
- `.github/workflows/ci_pancontrol.yml`: Pipeline de Integración Continua en GitHub Actions.

## Ejecución Local
```bash
python main.py
```

## Ejecución de Pruebas Unitarias
```bash
python -m unittest discover -s tests -v
```
