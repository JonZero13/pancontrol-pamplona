import tkinter as tk
from tkinter import ttk, messagebox
from productos import GestorProductos
from inventario import GestorInventario
from pedidos import GestorPedidos


class PanControlApp:
    def __init__(
        self,
        root: tk.Tk,
        gestor_productos: GestorProductos,
        gestor_inventario: GestorInventario,
        gestor_pedidos: GestorPedidos,
    ):
        self.root = root
        self.gestor_productos = gestor_productos
        self.gestor_inventario = gestor_inventario
        self.gestor_pedidos = gestor_pedidos
        self.carrito = []  # Lista de tuplas (codigo, nombre, cantidad, subtotal)

        self.root.title("PanControl Pamplona — Gestión de Pedidos e Inventario (MVP)")
        self.root.geometry("920x600")
        self.root.configure(bg="#F5F3EF")

        self._construir_ui()
        self._refrescar_todo()

    def _construir_ui(self):
        header = tk.Frame(self.root, bg="#5C3A21", pady=12, padx=16)
        header.pack(fill=tk.X)
        tk.Label(
            header,
            text="PANCONTROL PAMPLONA — Punto de Venta e Inventario",
            font=("Segoe UI", 14, "bold"),
            fg="white",
            bg="#5C3A21",
        ).pack(side=tk.LEFT)

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)

        self.tab_pos = ttk.Frame(notebook)
        self.tab_inv = ttk.Frame(notebook)
        self.tab_hist = ttk.Frame(notebook)

        notebook.add(self.tab_pos, text="  1. Toma de Pedidos (Caja)  ")
        notebook.add(self.tab_inv, text="  2. Inventario en Tiempo Real  ")
        notebook.add(self.tab_hist, text="  3. Historial de Ventas  ")

        self._construir_tab_pos()
        self._construir_tab_inv()
        self._construir_tab_hist()

    def _construir_tab_pos(self):
        frame_top = ttk.LabelFrame(self.tab_pos, text="Agregar Producto al Pedido", padding=10)
        frame_top.pack(fill=tk.X, padx=10, pady=8)

        ttk.Label(frame_top, text="Cliente:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.entry_cliente = ttk.Entry(frame_top, width=22)
        self.entry_cliente.insert(0, "Cliente Mostrador")
        self.entry_cliente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_top, text="Producto:").grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
        self.combo_producto = ttk.Combobox(frame_top, state="readonly", width=32)
        self.combo_producto.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frame_top, text="Cant:").grid(row=0, column=4, padx=5, pady=5, sticky=tk.W)
        self.spin_cantidad = ttk.Spinbox(frame_top, from_=1, to=100, width=6)
        self.spin_cantidad.set(1)
        self.spin_cantidad.grid(row=0, column=5, padx=5, pady=5)

        ttk.Button(frame_top, text="+ Agregar Ítem", command=self._agregar_al_carrito).grid(
            row=0, column=6, padx=8, pady=5
        )

        cols = ("codigo", "producto", "cantidad", "subtotal")
        self.tree_carrito = ttk.Treeview(self.tab_pos, columns=cols, show="headings", height=11)
        self.tree_carrito.heading("codigo", text="Código")
        self.tree_carrito.heading("producto", text="Producto")
        self.tree_carrito.heading("cantidad", text="Cantidad")
        self.tree_carrito.heading("subtotal", text="Subtotal ($ COP)")
        self.tree_carrito.column("codigo", width=100, anchor=tk.CENTER)
        self.tree_carrito.column("producto", width=340)
        self.tree_carrito.column("cantidad", width=110, anchor=tk.CENTER)
        self.tree_carrito.column("subtotal", width=160, anchor=tk.E)
        self.tree_carrito.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        frame_bottom = ttk.Frame(self.tab_pos, padding=10)
        frame_bottom.pack(fill=tk.X, padx=10, pady=5)

        self.lbl_total = ttk.Label(
            frame_bottom, text="TOTAL A PAGAR: $0 COP", font=("Segoe UI", 12, "bold")
        )
        self.lbl_total.pack(side=tk.LEFT)

        ttk.Button(frame_bottom, text="Vaciar Carrito", command=self._vaciar_carrito).pack(
            side=tk.RIGHT, padx=5
        )
        ttk.Button(
            frame_bottom, text="✔ Confirmar y Descontar Stock", command=self._confirmar_pedido
        ).pack(side=tk.RIGHT, padx=5)

    def _construir_tab_inv(self):
        cols = ("codigo", "nombre", "categoria", "precio", "stock", "estado")
        self.tree_inv = ttk.Treeview(self.tab_inv, columns=cols, show="headings", height=14)
        for col, title, w in [
            ("codigo", "Código", 90),
            ("nombre", "Producto", 260),
            ("categoria", "Categoría", 140),
            ("precio", "Precio ($ COP)", 120),
            ("stock", "Stock Actual", 100),
            ("estado", "Estado", 130),
        ]:
            self.tree_inv.heading(col, text=title)
            self.tree_inv.column(col, width=w, anchor=tk.CENTER if col != "nombre" else tk.W)
        self.tree_inv.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        frame_rep = ttk.Frame(self.tab_inv, padding=8)
        frame_rep.pack(fill=tk.X, padx=10)
        ttk.Button(
            frame_rep,
            text="+ Reponer 10 unidades al producto seleccionado",
            command=self._reponer_seleccionado,
        ).pack(side=tk.LEFT)

    def _construir_tab_hist(self):
        cols = ("id", "fecha", "cliente", "items", "total", "estado")
        self.tree_hist = ttk.Treeview(self.tab_hist, columns=cols, show="headings", height=15)
        for col, title, w in [
            ("id", "Pedido #", 80),
            ("fecha", "Fecha y Hora", 160),
            ("cliente", "Cliente", 180),
            ("items", "Detalle", 250),
            ("total", "Total ($ COP)", 120),
            ("estado", "Estado", 100),
        ]:
            self.tree_hist.heading(col, text=title)
            self.tree_hist.column(col, width=w, anchor=tk.CENTER if col != "items" else tk.W)
        self.tree_hist.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def _refrescar_todo(self):
        productos = self.gestor_productos.listar_productos()
        opciones = [
            f"{p.codigo} - {p.nombre} (${p.precio:,.0f} | Stock: {self.gestor_inventario.consultar_stock(p.codigo)})"
            for p in productos
        ]
        self.combo_producto["values"] = opciones
        if opciones and not self.combo_producto.get():
            self.combo_producto.current(0)

        for row in self.tree_inv.get_children():
            self.tree_inv.delete(row)
        for p in productos:
            stock = self.gestor_inventario.consultar_stock(p.codigo)
            estado = "Agotado" if stock == 0 else ("Stock Bajo" if stock <= 5 else "Disponible")
            self.tree_inv.insert(
                "", tk.END, values=(p.codigo, p.nombre, p.categoria, f"${p.precio:,.0f}", stock, estado)
            )

        for row in self.tree_hist.get_children():
            self.tree_hist.delete(row)
        for ped in self.gestor_pedidos.listar_pedidos():
            detalle = ", ".join(f"{it.cantidad}x {it.producto.nombre}" for it in ped.items)
            self.tree_hist.insert(
                "",
                tk.END,
                values=(
                    f"#{ped.id_pedido:03d}",
                    ped.fecha_hora,
                    ped.cliente,
                    detalle,
                    f"${ped.total:,.0f}",
                    ped.estado,
                ),
            )

    def _agregar_al_carrito(self):
        seleccion = self.combo_producto.get()
        if not seleccion:
            return
        codigo = seleccion.split(" - ")[0].strip()
        try:
            cantidad = int(self.spin_cantidad.get())
        except ValueError:
            messagebox.showerror("Error", "Ingrese una cantidad numérica válida.")
            return

        producto = self.gestor_productos.obtener_producto(codigo)
        if not self.gestor_inventario.verificar_disponibilidad(codigo, cantidad):
            disp = self.gestor_inventario.consultar_stock(codigo)
            messagebox.showwarning(
                "Stock Insuficiente", f"Solo hay {disp} unidades disponibles de {producto.nombre}."
            )
            return

        subtotal = producto.precio * cantidad
        self.carrito.append((codigo, producto.nombre, cantidad, subtotal))
        self._actualizar_tabla_carrito()

    def _actualizar_tabla_carrito(self):
        for row in self.tree_carrito.get_children():
            self.tree_carrito.delete(row)
        total = 0.0
        for cod, nom, cant, sub in self.carrito:
            total += sub
            self.tree_carrito.insert("", tk.END, values=(cod, nom, cant, f"${sub:,.0f}"))
        self.lbl_total.config(text=f"TOTAL A PAGAR: ${total:,.0f} COP")

    def _vaciar_carrito(self):
        self.carrito.clear()
        self._actualizar_tabla_carrito()

    def _confirmar_pedido(self):
        if not self.carrito:
            messagebox.showinfo("Carrito Vacío", "Agregue al menos un producto antes de confirmar.")
            return
        solicitudes = [(cod, cant) for cod, _, cant, _ in self.carrito]
        try:
            res = self.gestor_pedidos.crear_y_confirmar_pedido(
                cliente=self.entry_cliente.get(), solicitudes=solicitudes
            )
            messagebox.showinfo(
                "Pedido Registrado",
                f"Pedido #{res['pedido'].id_pedido:03d} confirmado.\n"
                f"Total cobrado: ${res['total']:,.0f} COP\n"
                f"Inventario actualizado automáticamente.",
            )
            self._vaciar_carrito()
            self._refrescar_todo()
        except Exception as exc:
            messagebox.showerror("Error al procesar pedido", str(exc))

    def _reponer_seleccionado(self):
        sel = self.tree_inv.selection()
        if not sel:
            messagebox.showinfo("Seleccione un producto", "Haga clic en un producto de la tabla.")
            return
        codigo = self.tree_inv.item(sel[0], "values")[0]
        self.gestor_inventario.reponer_stock(codigo, 10)
        self._refrescar_todo()
