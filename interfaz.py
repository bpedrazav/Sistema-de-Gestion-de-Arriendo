import tkinter as tk
from tkinter import ttk
from servicios import ServicioSistema
from reportes import grafico_arriendos_por_categoria, grafico_equipos_mas_arrendados

class VentanaPrincipal(tk.Tk):#lo tienen de hijo djskd
    def __init__(self):
        super().__init__()#llama a papito
        self.title("Sistema de Arriendos Deportivos")
        self.geometry("1080x720")

        #es como la tab main
        self.cuaderno = ttk.Notebook(self)
        self.cuaderno.pack(fill="both", expand=True, padx=10, pady=10)

        # las 4 tabs por categoria
        self.tab_equipos = ttk.Frame(self.cuaderno)
        self.tab_clientes = ttk.Frame(self.cuaderno)
        self.tab_arriendos = ttk.Frame(self.cuaderno)
        self.tab_reportes = ttk.Frame(self.cuaderno)

        # se agregan al principal
        self.cuaderno.add(self.tab_equipos, text="Equipos")
        self.cuaderno.add(self.tab_clientes, text="Clientes")
        self.cuaderno.add(self.tab_arriendos, text="Arriendos")
        self.cuaderno.add(self.tab_reportes, text="Reportes")

        #______________REPORTESSSSSSSSSSS________________
        btn1 = ttk.Button(self.tab_reportes, text="Grafico: Arriendos por Categoria", command=grafico_arriendos_por_categoria)
        btn1.pack(pady=20, padx=50, fill="x")

        btn2 = ttk.Button(self.tab_reportes, text="Grafico: Equipos Mas Pedidos", command=grafico_equipos_mas_arrendados)
        btn2.pack(pady=20, padx=50, fill="x")


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop() #pa q no se cierre
