# Importamos warnings para capturar y mostrar las filas malformadas que pandas omite.
import warnings

# Importamos Path para construir rutas desde la ubicación de este ejercicio.
from pathlib import Path

# Importamos pandas para cargar, analizar y exportar tablas de datos.
import pandas as pd

# Calculamos la carpeta raíz del proyecto sin depender de dónde se ejecute.
BASE_DIR = Path(__file__).resolve().parent.parent
# Definimos las rutas de entrada y salida de este bloque.
EQUIPOS_CSV = BASE_DIR / "datos" / "equipos.csv"
USUARIOS_JSON = BASE_DIR / "datos" / "usuarios.json"
RESULTADOS_DIR = BASE_DIR / "resultados"
EQUIPOS_IVA_CSV = RESULTADOS_DIR / "equipos_iva.csv"
USUARIOS_ACTIVOS_CSV = RESULTADOS_DIR / "usuarios_activos.csv"
# Indicamos las columnas que se necesitan para los cálculos del inventario.
CAMPOS_EQUIPO = {"codigo", "marca", "ram", "precio", "estado"}


# Leemos el CSV y avisamos claramente si se omite alguna fila malformada.
def leer_equipos(ruta_csv: Path) -> pd.DataFrame:
    # Guardamos las filas que pandas detecta con un número incorrecto de campos.
    filas_malformadas: list[list[str]] = []

    # Esta función permite a pandas omitir una fila y conservarla para informar.
    def registrar_fila_malformada(fila: list[str]) -> None:
        # Guardamos la fila para mostrar el total de incidencias al terminar.
        filas_malformadas.append(fila)

    # Capturamos también avisos del lector para no perder mensajes del análisis.
    with warnings.catch_warnings(record=True) as avisos:
        # Pedimos que pandas genere avisos para cada fila que tenga campos extra.
        warnings.simplefilter("always", pd.errors.ParserWarning)
        # Leemos el CSV permitiendo continuar tras avisar de filas malformadas.
        equipos = pd.read_csv(
            ruta_csv,
            encoding="utf-8",
            engine="python",
            on_bad_lines=registrar_fila_malformada,
        )
    # Informamos del número de filas omitidas por tener campos extra.
    if filas_malformadas:
        print(
            f"Aviso: se omitieron {len(filas_malformadas)} filas malformadas "
            "de equipos.csv por tener campos extra."
        )
    # Mostramos los avisos restantes que haya generado pandas.
    for aviso in avisos:
        print(f"Aviso de lectura del CSV: {aviso.message}")
    # Comprobamos que el archivo contiene las columnas que usa este ejercicio.
    faltan = CAMPOS_EQUIPO.difference(equipos.columns)
    # Detenemos el análisis con un mensaje útil si el formato no corresponde.
    if faltan:
        raise ValueError(f"Faltan columnas necesarias en equipos.csv: {sorted(faltan)}")
    # Devolvemos el DataFrame para que las otras funciones puedan analizarlo.
    return equipos


# Comprueba y convierte una columna a números sin ocultar valores inválidos.
def convertir_columna_numerica(equipos: pd.DataFrame, columna: str) -> None:
    # Convertimos valores numéricos y marcamos los que no se pueden interpretar.
    valores = pd.to_numeric(equipos[columna], errors="coerce")
    # Localizamos valores vacíos o no numéricos que impedirían el análisis.
    filas_invalidas = valores.isna()
    # Informamos de las filas que requieren corrección en el archivo de entrada.
    if filas_invalidas.any():
        # Sumamos dos para mostrar la fila original incluyendo la cabecera.
        filas_csv = (equipos.index[filas_invalidas] + 2).tolist()
        raise ValueError(
            f"La columna {columna!r} contiene valores vacíos o no numéricos "
            f"en las filas CSV {filas_csv}."
        )
    # Sustituimos el texto original por la columna numérica validada.
    equipos[columna] = valores


# Muestra el resumen y genera las exportaciones solicitadas.
def analizar_equipos() -> None:
    # Leemos las filas correctas y notificamos las que no se pueden analizar.
    equipos = leer_equipos(EQUIPOS_CSV)
    # Convertimos los dos campos numéricos antes de calcular promedios o precios.
    convertir_columna_numerica(equipos, "ram")
    convertir_columna_numerica(equipos, "precio")
    # Mostramos las primeras cinco filas como tabla.
    print("\nPrimeras cinco filas:")
    print(equipos.head(5).to_string(index=False))
    # Mostramos el número de equipos que sí se pudieron leer.
    print(f"\nNúmero de equipos analizados: {len(equipos)}")
    # Mostramos el precio medio del inventario analizado.
    print(f"Precio medio: {equipos['precio'].mean():.2f} €")
    # Buscamos las filas de los equipos con mayor y menor precio.
    equipo_mas_caro = equipos.loc[equipos["precio"].idxmax()]
    equipo_mas_barato = equipos.loc[equipos["precio"].idxmin()]
    # Mostramos todos los campos de los dos equipos con precios extremos.
    print("\nEquipo más caro:")
    print(equipo_mas_caro.to_string())
    print("\nEquipo más barato:")
    print(equipo_mas_barato.to_string())
    # Añadimos el precio con IVA y redondeamos cada importe a dos decimales.
    equipos["precio_iva"] = (equipos["precio"] * 1.21).round(2)
    # Creamos la carpeta de resultados si todavía no existe.
    RESULTADOS_DIR.mkdir(exist_ok=True)
    # Exportamos la tabla con IVA sin añadir una columna de índices.
    equipos.to_csv(EQUIPOS_IVA_CSV, index=False, encoding="utf-8")
    # Mostramos los recuentos de equipos agrupados por estado.
    print("\nEquipos por estado:")
    print(equipos["estado"].value_counts(dropna=False).to_string())
    # Mostramos los recuentos de equipos agrupados por marca.
    print("\nEquipos por marca:")
    print(equipos["marca"].value_counts(dropna=False).to_string())
    # Calculamos la memoria RAM media del parque.
    print(f"\nRAM media: {equipos['ram'].mean():.2f} GB")
    # Confirmamos la ubicación del CSV con los importes de IVA calculados.
    print(f"\nCSV con IVA guardado en: {EQUIPOS_IVA_CSV}")


# Lee el JSON de usuarios, filtra los activos y exporta solo nombre y correo.
def exportar_usuarios_activos() -> None:
    # Cargamos la lista JSON como una tabla de pandas.
    usuarios = pd.read_json(USUARIOS_JSON, encoding="utf-8")
    # Comprobamos que existan los campos requeridos por el filtro y la exportación.
    campos_necesarios = {"nombre", "correo", "activo"}
    # Informamos si el JSON no tiene el formato esperado.
    faltan = campos_necesarios.difference(usuarios.columns)
    if faltan:
        raise ValueError(f"Faltan campos necesarios en usuarios.json: {sorted(faltan)}")
    # Conservamos solo las filas cuyo campo activo sea verdadero.
    activos = usuarios.loc[usuarios["activo"].eq(True), ["nombre", "correo"]]
    # Creamos la carpeta de salida si todavía no existe.
    RESULTADOS_DIR.mkdir(exist_ok=True)
    # Exportamos únicamente nombre y correo, sin la columna índice de pandas.
    activos.to_csv(USUARIOS_ACTIVOS_CSV, index=False, encoding="utf-8")
    # Indicamos cuántos usuarios se exportaron y dónde quedó el archivo.
    print(f"Usuarios activos exportados: {len(activos)} ({USUARIOS_ACTIVOS_CSV})")


# Ejecutamos las dos prácticas del bloque cuando se inicia este archivo.
def main() -> None:
    # Mostramos el análisis del inventario y exportamos los equipos con IVA.
    analizar_equipos()
    # Exportamos los nombres y correos de los usuarios activos.
    exportar_usuarios_activos()


# Evitamos ejecutar el análisis cuando este archivo se importa desde otro módulo.
if __name__ == "__main__":
    # Iniciamos el recorrido del Bloque 6.
    main()
