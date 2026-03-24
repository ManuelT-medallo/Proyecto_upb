from tkinter import *
import tkinter as tk
from ventas import Ventas
from inventario import Inventario
from clientes import Clientes
from pedidos import Pedidos
from proveedor import Proveedor
from informacion import Informacion

class Container(tk.Frame):
    def __init__(self, padre, controlador):
        super().__init__(padre, bg="#665F5D")
        self.controlador = controlador
        self.frames = {}
        self.buttons = []
        self.widgets()
        for i in (Ventas, Inventario, Clientes, Pedidos, Proveedor, Informacion):
            frame = i(self.area)
            self.frames[i] = frame
            frame.config(bg="#9B8480", highlightbackground="gray", highlightthickness=1)
            frame.place(x=0, y=0, width=1100, height=610)
        self.show_frames(Ventas)

    def show_frames(self, container):
        frame = self.frames[container]
        frame.tkraise()

    def ventas(self):
        self.show_frames(Ventas)

    def inventario(self):
        self.show_frames(Inventario)

    def clientes(self):
        self.show_frames(Clientes)

    def pedidos(self):
        self.show_frames(Pedidos)

    def proveedor(self):
        self.show_frames(Proveedor)

    def informacion(self):
        self.show_frames(Informacion)

    def widgets(self):
        # Barra de botones
        nav = tk.Frame(self, bg="white", height=40)
        nav.pack(side=TOP, fill=X)
        nav.pack_propagate(False)

        btn_ventas = Button(nav, fg="black", text="Ventas", font="sans 16 bold", command=self.ventas)
        btn_ventas.place(x=0, y=0, width=184, height=40)

        btn_inventario = Button(nav, fg="black", text="Inventario", font="sans 16 bold", command=self.inventario)
        btn_inventario.place(x=184, y=0, width=184, height=40)

        btn_clientes = Button(nav, fg="black", text="Clientes", font="sans 16 bold", command=self.clientes)
        btn_clientes.place(x=369, y=0, width=184, height=40)

        btn_pedidos = Button(nav, fg="black", text="Pedidos", font="sans 16 bold", command=self.pedidos)
        btn_pedidos.place(x=554, y=0, width=184, height=40)

        btn_proveedor = Button(nav, fg="black", text="Proveedor", font="sans 16 bold", command=self.proveedor)
        btn_proveedor.place(x=739, y=0, width=184, height=40)

        btn_informacion = Button(nav, fg="black", text="Informacion", font="sans 16 bold", command=self.informacion)
        btn_informacion.place(x=923, y=0, width=184, height=40)

        self.buttons = [btn_ventas, btn_inventario, btn_clientes, btn_pedidos, btn_proveedor, btn_informacion]

        # Área de contenido
        self.area = tk.Frame(self, bg="#E62100")
        self.area.pack(side=TOP, fill=BOTH, expand=True)