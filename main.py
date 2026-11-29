from conexion import iniciarDB
from interfaz import VentanaPrincipal


if __name__ == "__main__":
    iniciarDB()
    app = VentanaPrincipal()
    app.mainloop()
