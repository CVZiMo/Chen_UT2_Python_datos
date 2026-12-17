# Importamos Path para construir rutas desde la ubicación de este ejercicio.
from pathlib import Path

# Importamos pandas para filtrar, agrupar y exportar los equipos.
import pandas as pd

# Reutilizamos la lectura y validación del CSV del Bloque 6.
from Bloque06_analisis_equipos import convertir_columna_numerica, leer_equipos

# Importamos estilos de openpyxl para dar formato al libro Excel.
from openpyxl.styles import Font, PatternFill

# Calculamos la carpeta raíz del proyecto desde ejercicios/.
BASE_DIR = Path(__file__).resolve().parent.parent
# Definimos las rutas de entrada y salida de este bloque.
EQUIPOS_CSV = BASE_DIR / "datos" / "equipos.csv"
RESULTADOS_DIR = BASE_DIR / "resultados"
INFORME_XLSX = RESULTADOS_DIR / "resumen_bloque09.xlsx"
VALOR_DEPARTAMENTO_CSV = RESULTADOS_DIR / "valor_por_departamento.csv"
PRECIO_MARCA_CSV = RESULTADOS_DIR / "precio_medio_por_marca.csv"
EQUIPOS_ESTADO_CSV = RESULTADOS_DIR / "equipos_por_estado.csv"


# Muestra las tablas y guarda los resultados de todos los análisis.
def crear_resumen() -> None:
    # Leemos los equipos usando el mismo control de filas malformadas del Bloque 6.
    equipos = leer_equipos(EQUIPOS_CSV)
    # Comprobamos y convertimos las columnas numéricas que se necesitan.
    convertir_columna_numerica(equipos, "ram")
    convertir_columna_numerica(equipos, "precio")
    # Pedimos la marca y quitamos espacios sobrantes al principio y al final.
    marca_buscada = input("Introduce la marca que quieres consultar: ").strip()
    # Normalizamos espacios y mayúsculas para comparar sin depender de su escritura.
    marca_normalizada = "".join(marca_buscada.split()).casefold()
    marcas_normalizadas = (
        equipos["marca"].astype("string").str.replace(r"\s+", "", regex=True).str.casefold()
    )
    # Separamos los equipos de la marca pedida.
    por_marca = equipos.loc[marcas_normalizadas.eq(marca_normalizada)].copy()
    # Separamos los equipos que tienen más de 16 GB de RAM.
    mas_de_16_gb = equipos.loc[equipos["ram"] > 16].copy()
    # Combinamos ambos filtros para preparar la lista de los precios más altos.
    seleccion = equipos.loc[
        marcas_normalizadas.eq(marca_normalizada) | equipos["ram"].gt(16)
    ].copy()
    # Ordenamos la selección por precio descendente y conservamos los tres primeros.
    tres_mas_caros = seleccion.sort_values("precio", ascending=False).head(3)
    # Mostramos los equipos de la marca indicada o un mensaje si no hay coincidencias.
    print(f"\nEquipos de la marca {marca_buscada!r}:")
    print(por_marca.to_string(index=False) if not por_marca.empty else "No se encontraron.")
    # Mostramos los equipos cuya RAM supera los 16 GB.
    print("\nEquipos con más de 16 GB de RAM:")
    print(
        mas_de_16_gb.to_string(index=False)
        if not mas_de_16_gb.empty
        else "No se encontraron."
    )
    # Mostramos los tres equipos más caros de la unión de los dos filtros.
    print("\nTres equipos más caros entre los resultados anteriores:")
    print(
        tres_mas_caros.to_string(index=False)
        if not tres_mas_caros.empty
        else "No hay equipos que ordenar."
    )
    # Sumamos los precios agrupando por departamento.
    valor_departamento = (
        equipos.groupby("departamento", dropna=False, as_index=False)["precio"]
        .sum()
        .rename(columns={"precio": "valor_total"})
    )
    # Calculamos el precio medio agrupando por marca.
    precio_marca = (
        equipos.groupby("marca", dropna=False, as_index=False)["precio"]
        .mean()
        .rename(columns={"precio": "precio_medio"})
    )
    # Contamos los equipos que hay para cada estado.
    equipos_estado = (
        equipos["estado"]
        .value_counts(dropna=False)
        .rename_axis("estado")
        .reset_index(name="numero_equipos")
    )
    # Mostramos los tres resúmenes agrupados en la consola.
    print("\nValor total por departamento:")
    print(valor_departamento.to_string(index=False))
    print("\nPrecio medio por marca:")
    print(precio_marca.to_string(index=False))
    print("\nNúmero de equipos por estado:")
    print(equipos_estado.to_string(index=False))
    # Creamos la carpeta resultados/ si todavía no existe.
    RESULTADOS_DIR.mkdir(exist_ok=True)
    # Exportamos cada tabla resumen a un CSV independiente.
    valor_departamento.to_csv(
        VALOR_DEPARTAMENTO_CSV,
        index=False,
        encoding="utf-8",
    )
    precio_marca.to_csv(PRECIO_MARCA_CSV, index=False, encoding="utf-8")
    equipos_estado.to_csv(EQUIPOS_ESTADO_CSV, index=False, encoding="utf-8")
    # Relacionamos el nombre de cada hoja con la tabla de su análisis.
    hojas = {
        "Marca consultada": por_marca,
        "RAM superior a 16": mas_de_16_gb,
        "Top 3 precios": tres_mas_caros,
        "Valor departamento": valor_departamento,
        "Precio medio marca": precio_marca,
        "Equipos por estado": equipos_estado,
    }
    # Creamos un libro con una hoja dedicada a cada análisis.
    with pd.ExcelWriter(INFORME_XLSX, engine="openpyxl") as escritor:
        # Escribimos cada tabla y aplicamos formato de lectura a su hoja.
        for nombre_hoja, tabla in hojas.items():
            # Guardamos la tabla sin añadir el índice de pandas como columna.
            tabla.to_excel(escritor, sheet_name=nombre_hoja, index=False)
            # Recuperamos la hoja para inmovilizar y formatear su cabecera.
            hoja = escritor.sheets[nombre_hoja]
            hoja.freeze_panes = "A2"
            hoja.auto_filter.ref = hoja.dimensions
            # Aplicamos fondo azul y texto blanco en negrita a los encabezados.
            for celda in hoja[1]:
                celda.font = Font(bold=True, color="FFFFFF")
                celda.fill = PatternFill(fill_type="solid", fgColor="4472C4")
            # Aplicamos formato monetario a los campos que contienen importes.
            for columna in ("precio", "valor_total", "precio_medio"):
                if columna in tabla.columns:
                    numero_columna = tabla.columns.get_loc(columna) + 1
                    for numero_fila in range(2, hoja.max_row + 1):
                        hoja.cell(
                            row=numero_fila,
                            column=numero_columna,
                        ).number_format = '#,##0.00 "€"'
    # Indicamos al usuario las rutas de todos los archivos exportados.
    print(f"\nInforme Excel guardado en: {INFORME_XLSX}")
    print(f"CSV de valor por departamento: {VALOR_DEPARTAMENTO_CSV}")
    print(f"CSV de precio medio por marca: {PRECIO_MARCA_CSV}")
    print(f"CSV de equipos por estado: {EQUIPOS_ESTADO_CSV}")


# Ejecutamos el análisis al iniciar directamente el archivo.
if __name__ == "__main__":
    # Creamos los resúmenes del Bloque 9.
    crear_resumen()
