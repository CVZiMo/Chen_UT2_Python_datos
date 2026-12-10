# Importamos datetime para poder obtener la fecha y la hora actuales.
from datetime import datetime

# Importamos Path para crear rutas de archivo de forma más clara.
from pathlib import Path

# Pedimos por consola el nivel del registro.
nivel = input("Nivel (INFO o ERROR): ")

# Pedimos el texto que queremos guardar.
mensaje = input("Mensaje: ")

# Solo guardamos el registro si el nivel es uno de los permitidos.
if nivel == "INFO" or nivel == "ERROR":
    # Obtenemos la fecha y la hora y les damos un formato legible.
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Unimos la carpeta y el nombre del archivo usando Path.
    ruta_log = Path("resultados") / "app.log"

    # Abrimos el archivo en modo "a" para conservar registros anteriores.
    with open(ruta_log, "a", encoding="utf-8") as archivo:
        # Escribimos fecha, nivel y mensaje en la misma línea.
        archivo.write(f"[{fecha}] [{nivel}] {mensaje}\n")

    # Avisamos de que el registro se ha guardado correctamente.
    print("Registro guardado.")
else:
    # Indicamos el error para que se pueda corregir el nivel introducido.
    print("Nivel no válido. Escribe INFO o ERROR.")

# Diferencias respecto a la versión anterior:
# - Antes la ruta era el texto "resultados\\app.log"; ahora se construye con Path.
# - Path une las partes de la ruta usando el separador adecuado para el sistema.
# - Esto mejora la claridad y la portabilidad, pero no hace más rápida la escritura.