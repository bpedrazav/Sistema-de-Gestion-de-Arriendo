import matplotlib.pyplot as plt
from conexion import obtenerSesion
from modelos import Arriendo


def grafico_arriendos_por_categoria():
    s = obtenerSesion()
    try:
        arriendos = s.query(Arriendo).all()
        if not arriendos:
            print("no hay nada para graficar")
            return

        conteo = {}

        for ar in arriendos:
            categoria = ar.equipo.categoria.nombre

            if categoria in conteo:
                conteo[categoria] += 1
            else:
                conteo[categoria] = 1 # es para hacer las listas del matplotilb

        nombres = list(conteo.keys())
        cantidades = list(conteo.values())

        plt.bar(nombres, cantidades)
        plt.title("Arriendos por Categoria")
        plt.show()
    finally:
        s.close()


def grafico_equipos_mas_arrendados():
    s = obtenerSesion()
    try:
        arriendos = s.query(Arriendo).all()
        if not arriendos:
            print("no hay nada para graficar")
            return

        conteo = {} #para poder ordenarlo mejor

        for ar in arriendos:
            equipo = ar.equipo.nombre # aca es el nombre del equipo

            if equipo in conteo:
                conteo[equipo] += 1
            else:
                conteo[equipo] = 1

        nombres = list(conteo.keys())
        cantidades = list(conteo.values())

        plt.bar(nombres, cantidades, color="green")
        plt.title("Equipos mas Arrendados")
        plt.show()
    finally:
        s.close()


if __name__ == "__main__":
    grafico_arriendos_por_categoria()
    grafico_equipos_mas_arrendados() 