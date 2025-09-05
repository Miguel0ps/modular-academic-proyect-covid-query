import pandas as pd
from sodapy import Socrata

# Cliente API
client = Socrata("www.datos.gov.co", None)

def obtener_datos(departamento, limite_registros):
    dataset_id = "gt2j-8ykr"
    # Filtramos usando el nombre del departamento (texto)
    filtro = f"departamento_nom='{departamento.upper()}'"

    try:
        results = client.get(
            dataset_id,
            limit=limite_registros,
            where=filtro
        )

        results_df = pd.DataFrame.from_records(results)

        # Columnas que realmente existen en el dataset
        columnas_requeridas = [
            "ciudad_municipio_nom",  # ciudad
            "departamento_nom",      # departamento
            "edad",                  # edad
            "fuente_tipo_contagio",  # tipo
            "estado",                # estado
            "pais_viajo_1_nom"       # país
            "fecha_muerte"           # fecha de muerte
        ]

        results_df = results_df[[c for c in columnas_requeridas if c in results_df.columns]]

        return results_df.to_dict(orient="records")

    except Exception as e:
        print(f"Error al consultar la API: {e}")
        return []
