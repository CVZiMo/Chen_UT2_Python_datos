# Importamos Path para construir rutas de datos y resultados.
from pathlib import Path

# Importamos pandas para contar, limpiar y exportar los registros.
import pandas as pd

# Localizamos la raíz del proyecto desde la carpeta ejercicios/.
BASE_DIR = Path(__file__).resolve().parent.parent
# Definimos el CSV sucio y los dos archivos que generará el ejercicio.
EQUIPOS_SUCIO_CSV = BASE_DIR / "datos" / "equipos_sucio.csv"
RESULTADOS_DIR = BASE_DIR / "resultados"
EQUIPOS_LIMPIO_CSV = RESULTADOS_DIR / "equipos_limpio.csv"
INCIDENCIAS_CSV = RESULTADOS_DIR / "incidencias.csv"
# Indicamos las columnas necesarias para limpiar cada registro.
CAMPOS_NECESARIOS = {"codigo", "marca", "precio"}


# Carga el CSV sucio y devuelve filas limpias junto con el informe de incidencias.
def limpiar_equipos() -> tuple[pd.DataFrame, pd.DataFrame]:
    # Leemos los códigos como texto para conservarlos sin cambios numéricos.
    equipos = pd.read_csv(
        EQUIPOS_SUCIO_CSV,
        encoding="utf-8",
        dtype={"codigo": "string", "marca": "string"},
    )
    # Verificamos que el archivo tenga las columnas que necesita la limpieza.
    faltan = CAMPOS_NECESARIOS.difference(equipos.columns)
    # Informamos de un formato incompatible en vez de escribir archivos incorrectos.
    if faltan:
        raise ValueError(
            f"Faltan columnas necesarias en equipos_sucio.csv: {sorted(faltan)}"
        )
    # Calculamos duplicados de fila completa para mostrarlos antes de limpiar.
    duplicados_fila = int(equipos.duplicated().sum())
    # Creamos una tabla con el total de valores repetidos y nulos por columna.
    estadisticas = pd.DataFrame(
        {
            "Duplicados": {
                columna: int(equipos[columna].dropna().duplicated().sum())
                for columna in equipos.columns
            },
            "Nulos": {
                columna: int(equipos[columna].isna().sum())
                for columna in equipos.columns
            },
        }
    )
    # Mostramos el resumen de valores repetidos y ausentes.
    print("Duplicados y nulos por columna:")
    print(estadisticas.to_string())
    # Mostramos aparte el total de filas que se repiten íntegramente.
    print(f"\nFilas duplicadas completas: {duplicados_fila}")
    # Conservamos el precio original para distinguir vacío de texto inválido.
    precio_original = equipos["precio"].copy()
    # Quitamos todos los espacios de la marca y dejamos formato de nombre propio.
    equipos["marca"] = (
        equipos["marca"]
        .astype("string")
        .str.replace(r"\s+", "", regex=True)
        .str.title()
        .replace({"Hp": "HP", "Ibm": "IBM"})
    )
    # Convertimos el precio a número y marcamos los valores no convertibles como nulos.
    equipos["precio"] = pd.to_numeric(equipos["precio"], errors="coerce")
    # Preparamos una lista de problemas, cada uno vinculado a su fila de origen.
    incidencias: list[dict[str, object]] = []
    # Guardamos las filas que no se pueden recuperar con los datos disponibles.
    filas_irrecuperables: set[int] = set()
    # Analizamos cada fila conservando su posición original en el CSV.
    for indice, equipo in equipos.iterrows():
        # La primera fila del archivo contiene la cabecera, por eso se suma dos.
        fila_original = int(indice) + 2
        # Preparamos los motivos que puedan invalidar el registro.
        motivos: list[str] = []
        # Un equipo sin código no se puede identificar de forma fiable.
        codigo = equipo["codigo"]
        if pd.isna(codigo) or not str(codigo).strip():
            motivos.append("código vacío")
        # Un precio vacío o no numérico impide calcular el valor del equipo.
        precio_convertido = equipo["precio"]
        if pd.isna(precio_convertido):
            if (
                pd.isna(precio_original.loc[indice])
                or not str(precio_original.loc[indice]).strip()
            ):
                motivos.append("precio vacío")
            else:
                motivos.append("precio no numérico")
        # Registramos el motivo y marcamos la fila para quitarla del archivo limpio.
        if motivos:
            filas_irrecuperables.add(indice)
            incidencias.append(
                {
                    "codigo": "" if pd.isna(codigo) else str(codigo).strip(),
                    "motivo": "; ".join(motivos),
                    "fila original": fila_original,
                }
            )
    # Detectamos filas que se volvieron iguales tras normalizar y convertir datos.
    duplicados_limpios = equipos.duplicated(keep="first")
    # Registramos cada duplicado exacto que se descartará conservando el primero.
    for indice in equipos.index[duplicados_limpios]:
        # Recuperamos el código y la fila correspondiente al CSV original.
        codigo = equipos.at[indice, "codigo"]
        codigo_texto = "" if pd.isna(codigo) else str(codigo).strip()
        fila_original = int(indice) + 2
        # Evitamos duplicar una incidencia si la fila ya era irrecuperable.
        if indice not in filas_irrecuperables:
            incidencias.append(
                {
                    "codigo": codigo_texto,
                    "motivo": "fila duplicada exacta; se conserva la primera",
                    "fila original": fila_original,
                }
            )
        # Quitamos la fila repetida de los registros finales.
        filas_irrecuperables.add(indice)
    # Quitamos los registros inválidos y los duplicados exactos.
    equipos_limpios = equipos.drop(index=list(filas_irrecuperables)).copy()
    # Convertimos los motivos recopilados en una tabla con las columnas pedidas.
    informe_incidencias = pd.DataFrame(
        incidencias,
        columns=["codigo", "motivo", "fila original"],
    )
    # Devolvemos ambas tablas para que se puedan guardar por separado.
    return equipos_limpios, informe_incidencias


# Guarda los equipos limpios y el informe de incidencias en resultados/.
def main() -> None:
    # Limpiamos los datos sin modificar el CSV de entrada.
    equipos_limpios, incidencias = limpiar_equipos()
    # Creamos la carpeta de salida si todavía no existe.
    RESULTADOS_DIR.mkdir(exist_ok=True)
    # Exportamos el conjunto limpio sin incluir el índice de pandas.
    equipos_limpios.to_csv(EQUIPOS_LIMPIO_CSV, index=False, encoding="utf-8")
    # Exportamos el detalle de cada registro descartado o duplicado.
    incidencias.to_csv(INCIDENCIAS_CSV, index=False, encoding="utf-8")
    # Informamos de las cantidades procesadas y de las rutas generadas.
    print(f"\nEquipos conservados: {len(equipos_limpios)}")
    print(f"Incidencias registradas: {len(incidencias)}")
    print(f"CSV limpio guardado en: {EQUIPOS_LIMPIO_CSV}")
    print(f"Informe de incidencias guardado en: {INCIDENCIAS_CSV}")


# Ejecutamos la limpieza solo cuando el archivo se inicia directamente.
if __name__ == "__main__":
    # Iniciamos el ejercicio del Bloque 8.
    main()
