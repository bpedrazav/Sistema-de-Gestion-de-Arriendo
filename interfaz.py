from datetime import date
import tkinter as tk
from tkinter import ttk, messagebox
from servicios import ServicioSistema
from reportes import grafico_arriendos_por_categoria, grafico_equipos_mas_arrendados


class VentanaPrincipal(tk.Tk): #heredado de tkinter
    def __init__(self):
        super().__init__() #llama a su papito
        self.title("Sistema de Arriendos Deportivos")
        self.geometry("1080x720")

        self.servicio = ServicioSistema() #se instancia la clase para poder usarla con todo

        # Notebook con las 5 pestañas
        self.cuaderno = ttk.Notebook(self) #contenedor de las ventanas
        self.cuaderno.pack(fill="both", expand=True, padx=10, pady=10)#ocupa todo

        self.tab_categorias = ttk.Frame(self.cuaderno)
        self.tab_equipos = ttk.Frame(self.cuaderno)
        self.tab_clientes = ttk.Frame(self.cuaderno) #crean marcos vacios para usarlos
        self.tab_arriendos = ttk.Frame(self.cuaderno)
        self.tab_reportes = ttk.Frame(self.cuaderno)

        self.cuaderno.add(self.tab_categorias, text="Categorias")
        self.cuaderno.add(self.tab_equipos, text="Equipos")
        self.cuaderno.add(self.tab_clientes, text="Clientes")
        self.cuaderno.add(self.tab_arriendos, text="Arriendos") #se agregan al contenedor con titulos
        self.cuaderno.add(self.tab_reportes, text="Reportes")

        self.armar_categorias()
        self.armar_equipos()
        self.armar_clientes()
        self.armar_arriendos() #se instancian para que se vean
        self.armar_reportes()

    # ==================== CATEGORIAS ====================
    def armar_categorias(self):
        form = ttk.Frame(self.tab_categorias) #formulario creadp
        form.pack(pady=10) #tamaño del formulario

        ttk.Label(form, text="ID (para editar/borrar):").grid(row=0, column=0, padx=5)#nombre de titulo
        self.ent_cat_id = ttk.Entry(form, width=8)#el input
        self.ent_cat_id.grid(row=0, column=1, padx=5)#dimensiones

        ttk.Label(form, text="Nombre:").grid(row=0, column=2, padx=5)#nombre de titulo
        self.ent_cat_nombre = ttk.Entry(form, width=22)#input
        self.ent_cat_nombre.grid(row=0, column=3, padx=5)#dimesiones

        ttk.Label(form, text="Descripción:").grid(row=0, column=4, padx=5)#lo
        self.ent_cat_desc = ttk.Entry(form, width=25)#mismo
        self.ent_cat_desc.grid(row=0, column=5, padx=5)#con estos

        ttk.Button(form, text="Crear", command=self.crear_categoria).grid(row=1, column=1, pady=10)#botones
        ttk.Button(form, text="Editar", command=self.editar_categoria).grid(row=1, column=2, pady=10)#y sus
        ttk.Button(form, text="Eliminar", command=self.eliminar_categoria).grid(row=1, column=3, pady=10)#acciones

        self.tabla_cat = ttk.Treeview(self.tab_categorias, columns=("id", "nombre", "desc"), show="headings")
        self.tabla_cat.heading("id", text="ID")
        self.tabla_cat.heading("nombre", text="Nombre") #no entendi
        self.tabla_cat.heading("desc", text="Descripción")
        self.tabla_cat.pack(fill="both", expand=True, padx=10, pady=10)

        self.cargar_categorias()

    def cargar_categorias(self): #llena las categorias al iniciar
        for fila in self.tabla_cat.get_children():
            self.tabla_cat.delete(fila) #recorre y elimina para no duplicar datso
        for c in self.servicio.listar_categoria():
            self.tabla_cat.insert("", "end", values=(c.id, c.nombre, c.descripcion)) #nose

    def crear_categoria(self):
        try:
            self.servicio.crear_categoria(self.ent_cat_nombre.get(), self.ent_cat_desc.get())#busca datos del input
            self.cargar_categorias()
            messagebox.showinfo("Listo", "Categoría creada")#si funciona avisa
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))#si no llora

    def editar_categoria(self):
        try:
            cat_id = int(self.ent_cat_id.get())#convierte el input a int
            self.servicio.actualizar_categoria(cat_id, self.ent_cat_nombre.get(), self.ent_cat_desc.get())
            self.cargar_categorias()
            messagebox.showinfo("Listo", "Categoría actualizada")#avisa si funciona
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))#sino llora

    def eliminar_categoria(self):
        try:
            cat_id = int(self.ent_cat_id.get())#exactamente lo mismo
            self.servicio.eliminar_categoria(cat_id)
            self.cargar_categorias()
            messagebox.showinfo("Listo", "Categoría eliminada")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ==================== EQUIPOS ====================
    def armar_equipos(self):
        form = ttk.Frame(self.tab_equipos)#crea el form de la tab
        form.pack(pady=10)

        ttk.Label(form, text="ID Equipo (editar/borrar):").grid(row=0, column=0, padx=5, pady=3)#titulos y dimensiones
        self.ent_eq_id = ttk.Entry(form, width=8)
        self.ent_eq_id.grid(row=0, column=1, padx=5, pady=3)

        ttk.Label(form, text="Tipo (acuatico/montaña/cancha):").grid(row=0, column=2, padx=5, pady=3)
        self.ent_eq_tipo = ttk.Entry(form, width=15)
        self.ent_eq_tipo.insert(0, "cancha")
        self.ent_eq_tipo.grid(row=0, column=3, padx=5, pady=3)

        ttk.Label(form, text="ID Categoría:").grid(row=0, column=4, padx=5, pady=3)
        self.ent_eq_cat = ttk.Entry(form, width=8)
        self.ent_eq_cat.grid(row=0, column=5, padx=5, pady=3)

        ttk.Label(form, text="Nombre:").grid(row=1, column=0, padx=5, pady=3)
        self.ent_eq_nombre = ttk.Entry(form, width=20)
        self.ent_eq_nombre.grid(row=1, column=1, padx=5, pady=3)

        ttk.Label(form, text="Precio diario:").grid(row=1, column=2, padx=5, pady=3)
        self.ent_eq_precio = ttk.Entry(form, width=12)
        self.ent_eq_precio.grid(row=1, column=3, padx=5, pady=3)

        ttk.Label(form, text="Stock total:").grid(row=1, column=4, padx=5, pady=3)
        self.ent_eq_stock = ttk.Entry(form, width=10)
        self.ent_eq_stock.grid(row=1, column=5, padx=5, pady=3)

        ttk.Button(form, text="Crear", command=self.crear_equipo).grid(row=2, column=0, pady=10)#botones
        ttk.Button(form, text="Editar", command=self.editar_equipo).grid(row=2, column=1, pady=10)#y
        ttk.Button(form, text="Eliminar", command=self.eliminar_equipo).grid(row=2, column=2, pady=10)#sus
        ttk.Button(form, text="Ver Todos", command=self.cargar_equipos).grid(row=2, column=4, pady=10)#funciones
        ttk.Button(form, text="Solo Disponibles", command=self.cargar_equipos_disponibles).grid(row=2, column=5, pady=10)#asociadas

        cols = ("id", "nombre", "cat", "precio", "total", "disp")
        self.tabla_eq = ttk.Treeview(self.tab_equipos, columns=cols, show="headings")
        self.tabla_eq.heading("id", text="ID")
        self.tabla_eq.heading("nombre", text="Nombre")
        self.tabla_eq.heading("cat", text="Categoría")
        self.tabla_eq.heading("precio", text="Precio Diario")#va ordenando
        self.tabla_eq.heading("total", text="Stock Total")#todos los elementos
        self.tabla_eq.heading("disp", text="Disponible")#para que no se aprete nada
        self.tabla_eq.column("id", width=60)
        self.tabla_eq.column("precio", width=110)
        self.tabla_eq.column("total", width=100)
        self.tabla_eq.column("disp", width=100)
        self.tabla_eq.pack(fill="both", expand=True, padx=10, pady=10)

        self.cargar_equipos()

    def cargar_equipos(self):
        for fila in self.tabla_eq.get_children():
            self.tabla_eq.delete(fila)
        for e in self.servicio.listar_equipos():
            self.tabla_eq.insert("", "end", values=(e.id, e.nombre, e.categoria.nombre, e.precio_diario, e.stock_total, e.stock_disponible))

    def cargar_equipos_disponibles(self):
        for fila in self.tabla_eq.get_children():
            self.tabla_eq.delete(fila)
        for e in self.servicio.listar_equipos(solo_disponibles=True):
            self.tabla_eq.insert("", "end", values=(e.id, e.nombre, e.categoria.nombre, e.precio_diario, e.stock_total, e.stock_disponible))

    def crear_equipo(self):
        try:
            tipo = self.ent_eq_tipo.get()
            nombre = self.ent_eq_nombre.get()
            cat_id = int(self.ent_eq_cat.get())
            precio = float(self.ent_eq_precio.get())
            stock = int(self.ent_eq_stock.get())
            self.servicio.crear_equipo(tipo, nombre, cat_id, precio, stock)
            self.cargar_equipos()
            messagebox.showinfo("Listo", "Equipo creado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def editar_equipo(self):
        try:
            eq_id = int(self.ent_eq_id.get())
            nombre = self.ent_eq_nombre.get()
            cat_id = int(self.ent_eq_cat.get())
            precio = float(self.ent_eq_precio.get())
            stock = int(self.ent_eq_stock.get())
            self.servicio.actualizar_equipo(eq_id, nombre, cat_id, precio, stock)
            self.cargar_equipos()
            messagebox.showinfo("Listo", "Equipo actualizado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar_equipo(self):
        try:
            eq_id = int(self.ent_eq_id.get())
            self.servicio.eliminar_equipo(eq_id)
            self.cargar_equipos()
            messagebox.showinfo("Listo", "Equipo eliminado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ==================== CLIENTES ====================
    def armar_clientes(self):
        form = ttk.Frame(self.tab_clientes)
        form.pack(pady=10)

        ttk.Label(form, text="ID (editar/borrar):").grid(row=0, column=0, padx=5)
        self.ent_cli_id = ttk.Entry(form, width=8)
        self.ent_cli_id.grid(row=0, column=1, padx=5)

        ttk.Label(form, text="Nombre:").grid(row=0, column=2, padx=5)
        self.ent_cli_nombre = ttk.Entry(form, width=20)
        self.ent_cli_nombre.grid(row=0, column=3, padx=5)

        ttk.Label(form, text="Correo:").grid(row=0, column=4, padx=5)
        self.ent_cli_correo = ttk.Entry(form, width=22)
        self.ent_cli_correo.grid(row=0, column=5, padx=5)

        ttk.Label(form, text="Teléfono:").grid(row=0, column=6, padx=5)
        self.ent_cli_tel = ttk.Entry(form, width=15)
        self.ent_cli_tel.grid(row=0, column=7, padx=5)

        ttk.Button(form, text="Crear", command=self.crear_cliente).grid(row=1, column=2, pady=10)
        ttk.Button(form, text="Editar", command=self.editar_cliente).grid(row=1, column=3, pady=10)
        ttk.Button(form, text="Eliminar", command=self.eliminar_cliente).grid(row=1, column=4, pady=10)

        self.tabla_cli = ttk.Treeview(self.tab_clientes, columns=("id", "nombre", "correo", "tel"), show="headings")
        self.tabla_cli.heading("id", text="ID")
        self.tabla_cli.heading("nombre", text="Nombre")
        self.tabla_cli.heading("correo", text="Correo")
        self.tabla_cli.heading("tel", text="Teléfono")
        self.tabla_cli.pack(fill="both", expand=True, padx=10, pady=10)

        self.cargar_clientes()

    def cargar_clientes(self):
        for fila in self.tabla_cli.get_children():
            self.tabla_cli.delete(fila)
        for c in self.servicio.listar_clientes():
            self.tabla_cli.insert("", "end", values=(c.id, c.nombre, c.correo, c.telefono))

    def crear_cliente(self):
        try:
            self.servicio.crear_cliente(self.ent_cli_nombre.get(), self.ent_cli_correo.get(), self.ent_cli_tel.get())
            self.cargar_clientes()
            messagebox.showinfo("Listo", "Cliente creado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def editar_cliente(self):
        try:
            cli_id = int(self.ent_cli_id.get())
            self.servicio.actualizar_cliente(cli_id, self.ent_cli_nombre.get(), self.ent_cli_correo.get(), self.ent_cli_tel.get())
            self.cargar_clientes()
            messagebox.showinfo("Listo", "Cliente actualizado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar_cliente(self):
        try:
            cli_id = int(self.ent_cli_id.get())
            self.servicio.eliminar_cliente(cli_id)
            self.cargar_clientes()
            messagebox.showinfo("Listo", "Cliente eliminado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ==================== ARRIENDOS ====================
    def armar_arriendos(self):
        form = ttk.Frame(self.tab_arriendos)
        form.pack(pady=10)

        ttk.Label(form, text="ID Cliente:").grid(row=0, column=0, padx=5, pady=3)
        self.ent_arr_cli = ttk.Entry(form, width=10)
        self.ent_arr_cli.grid(row=0, column=1, padx=5, pady=3)

        ttk.Label(form, text="ID Equipo:").grid(row=0, column=2, padx=5, pady=3)
        self.ent_arr_eq = ttk.Entry(form, width=10)
        self.ent_arr_eq.grid(row=0, column=3, padx=5, pady=3)

        ttk.Label(form, text="Cantidad:").grid(row=0, column=4, padx=5, pady=3)
        self.ent_arr_cant = ttk.Entry(form, width=10)
        self.ent_arr_cant.grid(row=0, column=5, padx=5, pady=3)

        ttk.Label(form, text="Fecha fin (AAAA-MM-DD):").grid(row=1, column=0, padx=5, pady=3)
        self.ent_arr_fin = ttk.Entry(form, width=15)
        self.ent_arr_fin.insert(0, str(date.today()))
        self.ent_arr_fin.grid(row=1, column=1, padx=5, pady=3)

        ttk.Label(form, text="ID Arriendo (devolver):").grid(row=1, column=2, padx=5, pady=3)
        self.ent_arr_id = ttk.Entry(form, width=10)
        self.ent_arr_id.grid(row=1, column=3, padx=5, pady=3)

        ttk.Button(form, text="Arrendar", command=self.registrar_arriendo).grid(row=2, column=0, pady=10)
        ttk.Button(form, text="Devolver", command=self.devolver_arriendo).grid(row=2, column=1, pady=10)
        ttk.Button(form, text="Ver Historial", command=self.cargar_arriendos).grid(row=2, column=3, pady=10)
        ttk.Button(form, text="Solo Activos", command=self.cargar_arriendos_activos).grid(row=2, column=4, pady=10)

        cols = ("id", "cliente", "equipo", "cant", "inicio", "fin", "estado")
        self.tabla_arr = ttk.Treeview(self.tab_arriendos, columns=cols, show="headings")
        self.tabla_arr.heading("id", text="ID")
        self.tabla_arr.heading("cliente", text="Cliente")
        self.tabla_arr.heading("equipo", text="Equipo")
        self.tabla_arr.heading("cant", text="Cantidad")
        self.tabla_arr.heading("inicio", text="Inicio")
        self.tabla_arr.heading("fin", text="Fin Prevista")
        self.tabla_arr.heading("estado", text="Estado")
        self.tabla_arr.column("id", width=50)
        self.tabla_arr.column("cant", width=80)
        self.tabla_arr.column("inicio", width=110)
        self.tabla_arr.column("fin", width=110)
        self.tabla_arr.column("estado", width=100)
        self.tabla_arr.pack(fill="both", expand=True, padx=10, pady=10)

        self.cargar_arriendos()

    def cargar_arriendos(self):
        for fila in self.tabla_arr.get_children():
            self.tabla_arr.delete(fila)
        for a in self.servicio.listar_arriendos():
            self.tabla_arr.insert("", "end", values=(a.id, a.cliente.nombre, a.equipo.nombre, a.cantidad, a.fecha_inicio, a.fecha_fin_prevista, a.estado))

    def cargar_arriendos_activos(self):
        for fila in self.tabla_arr.get_children():
            self.tabla_arr.delete(fila)
        for a in self.servicio.listar_arriendos(solo_activos=True):
            self.tabla_arr.insert("", "end", values=(a.id, a.cliente.nombre, a.equipo.nombre, a.cantidad, a.fecha_inicio, a.fecha_fin_prevista, a.estado))

    def registrar_arriendo(self):
        try:
            cli_id = int(self.ent_arr_cli.get())
            eq_id = int(self.ent_arr_eq.get())
            cant = int(self.ent_arr_cant.get())
            fecha_fin = date.fromisoformat(self.ent_arr_fin.get())
            self.servicio.registrar_arriendo(cli_id, eq_id, cant, fecha_fin)
            self.cargar_arriendos()
            self.cargar_equipos()
            messagebox.showinfo("Listo", "Arriendo registrado")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def devolver_arriendo(self):
        try:
            arr_id = int(self.ent_arr_id.get())
            self.servicio.devolver_arriendo(arr_id)
            self.cargar_arriendos()
            self.cargar_equipos()
            messagebox.showinfo("Listo", "Arriendo devuelto")
        except ValueError:
            messagebox.showerror("Error", "Ingresa números válidos (y fecha AAAA-MM-DD si corresponde)")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ==================== REPORTES ====================
    def armar_reportes(self):
        btn1 = ttk.Button(self.tab_reportes, text="Grafico: Arriendos por Categoria", command=grafico_arriendos_por_categoria)
        btn1.pack(pady=20, padx=50, fill="x")

        btn2 = ttk.Button(self.tab_reportes, text="Grafico: Equipos Mas Pedidos", command=grafico_equipos_mas_arrendados)
        btn2.pack(pady=20, padx=50, fill="x")


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()