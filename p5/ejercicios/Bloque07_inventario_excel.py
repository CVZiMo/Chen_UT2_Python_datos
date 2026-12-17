# Importamos Path para localizar las entradas y salidas dentro del proyecto.
from pathlib import Path

# Importamos pandas para leer el libro y preparar sus tablas.
import pandas as pd

# Importamos estilos de openpyxl para dar formato al informe.
from openpyxl.styles import Font, PatternFill

# Calculamos la carpeta raíz del proyecto desde ejercicios/.
BASE_DIR = Path(__file__).resolve().parent.parent
# Definimos el Excel de entrada, el informe y la carpeta de salida.
INVENTARIO_XLSX = BASE_DIR / "datos" / "inventario.xlsx"
RESULTADOS_DIR = BASE_DIR / "resultados"
INFORME_XLSX = RESULTADOS_DIR / "informe.xlsx"
# Definimos los nombres de las columnas necesarias.
CAMPOS_NECESARIOS = {"estado", "precio"}


# Lee el inventario, filtra equipos disponibles y calcula su valor total.
def crear_informe() -> None:
    # Leemos la hoja inicial del libro de inventario.
    inventario = pd.read_excel(INVENTARIO_XLSX, engine="openpyxl")
    # Validamos que existan las columnas utilizadas por este ejercicio.
    faltan = CAMPOS_NECESARIOS.difference(inventario.columns)
    # Detenemos el informe con un mensaje concreto si el esquema no coincide.
    if faltan:
        raise ValueError(
            f"Faltan columnas necesarias en inventario.xlsx: {sorted(faltan)}"
        )
    # Convertimos el precio a número y dejamos que los errores sean visibles.
    try:
        inventario["precio"] = pd.to_numeric(inventario["precio"], errors="raise")
    # Damos contexto al error sin continuar con importes incorrectos.
    except (TypeError, ValueError) as error:
        raise ValueError("La columna precio de inventario.xlsx debe ser numérica.") from error
    # Filtramos las filas cuyo estado sea Disponible, ignorando espacios y mayúsculas.
    disponibles = inventario.loc[
        inventario["estado"].astype("string").str.strip().str.casefold().eq("disponible")
    ]
    # Sumamos los precios de los equipos disponibles.
    valor_total = disponibles["precio"].sum()
    # Creamos un resumen sencillo con cantidad y valor de los equipos disponibles.
    resumen = pd.DataFrame(
        {
            "Indicador": ["Equipos disponibles", "Valor total disponible"],
            "Valor": [len(disponibles), valor_total],
        }
    )
    # Creamos la carpeta de salida si todavía no existe.
    RESULTADOS_DIR.mkdir(exist_ok=True)
    # Escribimos las dos hojas del libro de resultados.
    with pd.ExcelWriter(INFORME_XLSX, engine="openpyxl") as escritor:
        # Guardamos el inventario completo en la hoja Inventario.
        inventario.to_excel(escritor, sheet_name="Inventario", index=False)
        # Guardamos los cálculos de equipos disponibles en la hoja Resumen.
        resumen.to_excel(escritor, sheet_name="Resumen", index=False)
        # Guardamos acceso a ambas hojas para aplicar el mismo formato.
        hoja_inventario = escritor.sheets["Inventario"]
        hoja_resumen = escritor.sheets["Resumen"]
        # Inmovilizamos la primera fila para conservar visible la cabecera.
        for hoja in (hoja_inventario, hoja_resumen):
            hoja.freeze_panes = "A2"
            # Damos fondo azul y texto blanco en negrita a cada celda de cabecera.
            for celda in hoja[1]:
                celda.font = Font(bold=True, color="FFFFFF")
                celda.fill = PatternFill(
                    fill_type="solid",
                    fgColor="4472C4",
                )
        # Localizamos la columna precio de la hoja de inventario.
        if "precio" in inventario.columns:
            columna_precio = inventario.columns.get_loc("precio") + 1
            # Aplicamos formato monetario con euros a cada importe.
            for fila in range(2, hoja_inventario.max_row + 1):
                hoja_inventario.cell(row=fila, column=columna_precio).number_format = (
                    '#,##0.00 "€"'
                )
        # Aplicamos también formato monetario al total de la hoja resumen.
        hoja_resumen["B3"].number_format = '#,##0.00 "€"'
    # Mostramos el resultado del filtro y el total calculado.
    print(f"Equipos disponibles: {len(disponibles)}")
    print(f"Valor total disponible: {valor_total:.2f} €")
    # Confirmamos dónde se guardó el informe con sus dos hojas.
    print(f"Informe Excel guardado en: {INFORME_XLSX}")


# Ejecutamos la creación del informe cuando se inicia el archivo.
if __name__ == "__main__":
    # Generamos el informe del Bloque 7.
    crear_informe()
