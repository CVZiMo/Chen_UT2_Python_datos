# Importamos Path para construir rutas independientes del sistema operativo.
from pathlib import Path

# Localizamos la raíz del proyecto a partir de la ubicación de este script.
BASE_DIR = Path(__file__).resolve().parent.parent

# Construimos la ruta de la carpeta de datos desde la raíz del proyecto.
DATOS_DIR = BASE_DIR / "datos"

# Comprobamos si datos/ existe antes de intentar listar su contenido.
if not DATOS_DIR.exists():
    # Creamos datos/ si todavía no existe.
    DATOS_DIR.mkdir(parents=True)
    # Informamos que la carpeta se creó.
    print("La carpeta datos/ no existia y se ha creado.")
# Comprobamos que la ruta datos/ sea realmente una carpeta.
elif not DATOS_DIR.is_dir():
    # Informamos del problema sin ocultar el error.
    raise NotADirectoryError(f"La ruta {DATOS_DIR} no es una carpeta.")
# Informamos que datos/ ya existía.
else:
    # Confirmamos que podemos continuar con la carpeta de datos.
    print("La carpeta datos/ existe.")

# Guardamos los archivos directamente dentro de datos/, sin incluir subcarpetas.
archivos = [ruta for ruta in DATOS_DIR.iterdir() if ruta.is_file()]

# Mostramos un título para la lista de archivos.
print("\nArchivos de datos/:")

# Recorremos cada archivo para enseñar su nombre y extensión.
for archivo in archivos:
    # Usamos un texto claro cuando el archivo no tiene extensión.
    extension_archivo = archivo.suffix if archivo.suffix else "(sin extension)"
    # Mostramos el nombre completo y su extensión.
    print(f"- {archivo.name} - extension: {extension_archivo}")

# Mostramos cuántos archivos se encontraron.
print(f"Total de archivos: {len(archivos)}")

# Preparamos variables para recordar el archivo de mayor tamano.
archivo_mayor = None
# Empezamos con un tamano que cualquier archivo real superara.
tamano_mayor = -1

# Mostramos el tamano de cada archivo y buscamos el mas grande.
print("\nTamano de los archivos:")
# Recorremos de nuevo la lista para calcular los tamaños.
for archivo in archivos:
    # Obtenemos el tamano en bytes y lo convertimos a kilobytes.
    tamano_bytes = archivo.stat().st_size
    # Convertimos bytes a KB usando 1024 bytes por KB.
    tamano_kb = tamano_bytes / 1024
    # Mostramos el tamaño con dos cifras decimales.
    print(f"- {archivo.name}: {tamano_kb:.2f} KB")
    # Actualizamos el archivo mayor cuando encontramos uno más grande.
    if tamano_bytes > tamano_mayor:
        # Guardamos el nuevo tamaño máximo.
        tamano_mayor = tamano_bytes
        # Guardamos el archivo que tiene ese tamaño.
        archivo_mayor = archivo

# Indicamos el archivo más grande o que la carpeta está vacía.
if archivo_mayor is None:
    # Informamos que no hay archivos cuyo tamaño se pueda comparar.
    print("No hay archivos para determinar cual es el mas grande.")
# Mostramos el archivo de mayor tamaño si hay alguno.
else:
    # Convertimos el tamaño máximo a KB para mostrarlo.
    tamano_mayor_kb = tamano_mayor / 1024
    # Informamos el nombre y tamaño del archivo más grande.
    print(f"Archivo mas grande: {archivo_mayor.name} ({tamano_mayor_kb:.2f} KB)")

# Pedimos la extensión que se quiere buscar y normalizamos mayúsculas y espacios.
extension_buscada = input("\nQue extension quieres buscar (.csv o .json)? ").strip().lower()

# Permitimos escribir csv o json sin el punto inicial.
if not extension_buscada.startswith("."):
    # Añadimos el punto necesario para construir el patrón de glob().
    extension_buscada = f".{extension_buscada}"

# Validamos la extensión solicitada para aceptar solo las indicadas en el ejercicio.
if extension_buscada not in (".csv", ".json"):
    # Explicamos el valor válido y terminamos con un código de error.
    raise ValueError("Extension no valida. Escribe .csv o .json.")

# Buscamos archivos de esa extensión usando glob().
archivos_filtrados = [
    ruta for ruta in DATOS_DIR.glob(f"*{extension_buscada}") if ruta.is_file()
]

# Mostramos los archivos encontrados o informamos si no hay ninguno.
if archivos_filtrados:
    # Indicamos la extensión que se ha encontrado.
    print(f"\nArchivos con extension {extension_buscada}:")
    # Recorremos únicamente los archivos coincidentes.
    for archivo in archivos_filtrados:
        # Mostramos el nombre de cada coincidencia.
        print(f"- {archivo.name}")
# Informamos cuando glob() no encuentra archivos de esa extensión.
else:
    # Evitamos dejar al usuario sin respuesta si no hay coincidencias.
    print(f"No hay archivos con extension {extension_buscada} en datos/.")
