from ui import pedir_datos_usuario, mostrar_datos
from api import obtener_datos

def main():
    departamento, limite = pedir_datos_usuario()
    datos = obtener_datos(departamento, limite)
    if datos:
        mostrar_datos(datos)
    else:
        print("No se encontraron datos.")

if __name__ == "__main__":
    main()
