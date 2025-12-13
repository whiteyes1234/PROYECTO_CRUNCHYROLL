
import pyodbc

def conectar_bd(server, bd, usuario, contrasena):
    try:
        return pyodbc.connect(
            f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={bd};UID={usuario};PWD={contrasena}'
        )
    except pyodbc.Error as e:
        raise ConnectionError(f"No se pudo conectar a la base de datos: {str(e)}")
