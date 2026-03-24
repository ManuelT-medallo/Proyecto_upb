import sqlite3
from tkinter import *
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog


class Ventas(tk.Frame):
    db_name = "database.db"

    def __init__(self, padre):
        super().__init__(padre)
        self.numero_factura = self.obtener_numero_factura_actual
        self.widgets()
        self.cargar_prductos()

    def obtener_numero_factura_actual(self):
        try:
            conn = sqlite3.connect(self.db_name)
            c = conn.cursor()
            c.execute("SELECT MAX(factura) FROM ventas")
            last_invoice_number = c.fetchall()[0]
            conn.close()
            return last_invoice_number + 1 if last_invoice_number is not None else 1
        except sqlite3.Error as e:
            print("Error obteniendo el numero de factura actual", e)
            return 1
    
    def cargar_prductos(self):
        try:
            conn = sqlite3.connect(self.db_name)
            c = conn.cursor()
            c.execute("SELECT articulo FROM articulos")
            self.products = [product[0] for product in c.fetchall()]
            self.entry_producto["values"] = self.products
            conn.close()
        except sqlite3.Error as e:
            print("Error cargando productos: ", e)

    def agregar_articulo(self):
        cliente = self.entry_cliente.get()
        producto = self.entry_producto.get()
        cantidad = self.entry_cantidad.get()

        if not cliente:
            messagebox.showerror("Error", "Por favor seleccione un cliente")

        if not producto:
            messagebox.showerror("Error", "Por favor seleccione un producto")

        if not cantidad.isdigit() or int(cantidad) <= 0:
            messagebox.showerror("Error", "Por favor ingrese una cantidad valida")
           
        cantidad = int(cantidad)    
        cliente = self.entry_cliente.get()

        try:
            conn= sqlite3.connect(self.db_name)
            c = conn.cursor()
            c.execute("SELECT precio, talla, stock, FROM articulos WHERE articulo=?", (producto))
            resultado = c.fetchone()

            if resultado is None:
                messagebox.showerror("Error", "Producto no encontrado.")
                return
            
            precio, talla, stock = resultado

            if cantidad > stock:
                messagebox.showerror("Error", f"Stock insuficiente. Solo hay {stock} unidades disponibles")

            total = precio * cantidad  
            total_cop = "{:,.0f}".format(total)

            self.tre.insert("", "end", values=(self.numero_factura, cliente, producto, "{:,.0f}".format(precio), cantidad, total_cop))
            self.productos_seleccionados.append((self.numero_factura), cliente, producto, precio, cantidad, total_cop, talla)

    def widgets(self):
         labelframe = tk.LabelFrame(self, font="sans 12 bold", background="#9B8480")
         labelframe.place(x=25, y=30, width=1045, height=180)

         label_cliente = tk.Label(labelframe, text="Cliente: ", font="sans 14 bold", bg="#9B8480")
         label_cliente.place(x=10, y=11)
         self.entry_cliente = ttk.Combobox(labelframe, font="sans 14 bold")
         self.entry_cliente.place(x=120, y=8, width=260, height=40)

         label_producto = tk.Label(labelframe, text="Producto: ", font="sans 14 bold", bg="#9B8480")
         label_producto.place(x=10, y=70)
         self.entry_producto = ttk.Combobox(labelframe, font="sans 14 bold")
         self.entry_producto.place(x=120, y=66, width=260, height=40)

         label_cantidad = tk.Label(labelframe, text="Cantidad: ", font="sans 14 bold", bg="#9B8480")
         label_cantidad.place(x=500, y=11)
         self.entry_cantidad = ttk.Entry(labelframe, font="sans 14 bold")
         self.entry_cantidad.place(x=610, y=8, width=100, height=40)

         self.label_stock = tk.Label(labelframe, text="Stock: ", font="sans 14 bold", bg="#9B8480")
         self.label_stock.place(x=500, y=70)

         label_factura = tk.Label(labelframe, text="Numero de Factura", font="sans 14 bold", bg="#9B8480")
         label_factura.place(x=750, y=11)

         self.label_numero_factura = tk.Label(labelframe, text=f"{self.numero_factura}", font="sans 14 bold", bg="#9B8480")
         self.label_numero_factura.place(x=950, y=11)

         boton_agregar = tk.Button(labelframe, text="Agregar Articulo", font="sans 14 bold")
         boton_agregar.place(x=90, y=120, width=200, height=40)

         boton_eliminar = tk.Button(labelframe, text="Eliminar Articulo", font="sans 14 bold")
         boton_eliminar.place(x=310, y=120, width=200, height=40)

         boton_editar = tk.Button(labelframe, text="Editar Articulo", font="sans 14 bold")
         boton_editar.place(x=530 , y=120, width=200, height=40)

         boton_limpiar = tk.Button(labelframe, text="Limpiar Lista", font="sans 14 bold")
         boton_limpiar.place(x=750, y=120, width=200, height=40)

         treFrame = tk.Frame(self, bg="white")
         treFrame.place(x=70, y=220, width=980, height=300)

         scrol_y = ttk.Scrollbar(treFrame)
         scrol_y.pack(side=RIGHT, fill=Y)

         scrol_x = ttk.Scrollbar(treFrame, orient=HORIZONTAL)
         scrol_x.pack(side=BOTTOM, fill=X)

         self.tre = ttk.Treeview(treFrame, yscrollcommand=scrol_y.set, xscrollcommand=scrol_x.set, height=40, columns=("Factura", "Cliente", "Producto", "Precio", "Cantidad", "Total"), show="headings")
         self.tre.pack(expand=True, fill=BOTH)

         scrol_y.config(command=self.tre.yview)
         scrol_x.config(command=self.tre.xview)

         self.tre.heading("Factura", text="Factura") 
         self.tre.heading("Cliente", text="Cliente") 
         self.tre.heading("Producto", text="Producto") 
         self.tre.heading("Precio", text="Precio") 
         self.tre.heading("Cantidad", text="Cantidad") 
         self.tre.heading("Total", text="Total") 

         self.tre.column("Factura", width=70, anchor="center")
         self.tre.column("Cliente", width=250, anchor="center")
         self.tre.column("Producto", width=120, anchor="center")
         self.tre.column("Precio", width=120, anchor="center")
         self.tre.column("Cantidad", width=120, anchor="center")
         self.tre.column("Total", width=150, anchor="center")

         self.label_precio_total = tk.Label(self, text="Precio a Pagar: $ 0 ",font="sans 18 bold" , bg="#9B8480")
         self.label_precio_total.place(x=680, y=550)

         boton_pagar = tk.Button(self, text="Pagar", font="sans 14 bold")
         boton_pagar.place(x=70, y=550, width=180, height=40)

         boton_ver_ventas = tk.Button(self, text="Ver ventas realizadas", font="sans 14 bold")
         boton_ver_ventas.place(x=290, y=550, width=280, height=40)





         






        

