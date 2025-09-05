from tabulate import tabulate

def pedir_datos_usuario():
    """
    Solicita al usuario el nombre del departamento y el límite de registros.
    """
    departamento = input("Ingrese el nombre del departamento: ").strip()

    while True:
        try:
            limite = int(input("Ingrese el número de registros a consultar: "))
            if limite <= 0:
                print("⚠️ Debe ingresar un número mayor a 0.")
                continue
            break
        except ValueError:
            print("⚠️ Debe ingresar un número válido.")
    
    return departamento, limite


def mostrar_datos(datos):
    """
    Muestra los resultados en una tabla con tabulate.
    """
    if not datos:
        print("⚠️ No se encontraron datos para la consulta.")
        return

    # Convertimos los registros a filas para tabulate
    tabla = []
    for d in datos:
        ciudad = d.get("ciudad_municipio_nom", "N/A")
        departamento = d.get("departamento_nom", "N/A")
        edad = d.get("edad", "N/A")
        tipo = d.get("fuente_tipo_contagio", "N/A")
        estado = d.get("estado", "N/A")
        pais = d.get("pais_viajo_1_nom", "N/A")

        tabla.append([ciudad, departamento, edad, tipo, estado, pais])

    # Encabezados
    headers = ["Ciudad", "Departamento", "Edad", "Tipo", "Estado", "País de viaje"]

    # Imprimir tabla con estilo fancy_grid
    print(tabulate(tabla, headers=headers, tablefmt="fancy_grid"))
