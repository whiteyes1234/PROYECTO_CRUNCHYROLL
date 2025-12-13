
from app.gui.auth import LoginApp
from app.utils.db import conectar_bd
import tkinter as tk
import os
import sys

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

def main():
    # Configuración de conexión
    server = 'localhost'
    bd = 'PROYECTO_CRUNCHYROLL'
    usuario = 'sa'
    contrasena = '123'

    # Conexión a la base de datos
    conexion = None
    try:
        conexion = conectar_bd(server, bd, usuario, contrasena)
    except ConnectionError as e:
        print(e)


    # Iniciar la aplicación
    root = tk.Tk()
    root.iconbitmap(os.path.join(os.path.dirname(__file__), "iconos", "icono.ico"))
    app = LoginApp(root, conexion)
    root.mainloop()

if __name__ == "__main__":
    main()
