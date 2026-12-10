# Importamos csv para leer y escribir el inventario en formato CSV.
import csv

# Importamos math para rechazar valores de precio que no sean finitos.
import math

# Importamos Path para construir rutas independientes de la carpeta de ejecución.
from pathlib import Path

# Localizamos la raíz del proyecto a partir de la ubicación de este archivo.
BASE_DIR = Path(__file__).resolve().parent.parent
# Construimos la ruta del inventario de partida.
ARCHIVO_CSV = BASE_DIR / "datos" / "equipos.csv"
# Definimos las columnas que contiene cada equipo.
CAMPOS = [
    "codigo",
    "dispositivo",
    "marca",
    "modelo",
    "ram",
    "precio",
    "departamento",
    "estado",
]

# Leemos todos los equipos del archivo y conservamos los valores como texto.
def leer_equipos(ruta_csv: Path = ARCHIVO_CSV) -> list[dict[str, str | None]]:
    # Abrimos el CSV con la codificación y el modo de nueva línea adecuados.
    with ruta_csv.open("r", encoding="utf-8", newline="") as archivo:
        # DictReader relaciona cada columna con su nombre de cabecera.
        lector = csv.DictReader(archivo)
        # Devolvemos cada fila como un diccionario independiente.
        return [dict(equipo) for equipo in lector]

# Convertimos los precios válidos e informamos explícitamente de los incorrectos.
def obtener_precios_validos(
    equipos: list[dict[str, str | None]],
) -> list[tuple[dict[str, str | None], float]]:
    # Preparamos una lista con cada equipo y su precio numérico.
    precios_validos: list[tuple[dict[str, str | None], float]] = []
    # Recorremos los equipos usando números de fila desde el primero tras la cabecera.
    for numero_fila, equipo in enumerate(equipos, start=2):
        # Recuperamos el precio, que puede faltar o estar vacío en el CSV.
        precio_texto = equipo.get("precio")
        # Informamos cuando el precio está vacío en vez de ignorarlo.
        if precio_texto is None or not precio_texto.strip():
            print(f"Aviso: la fila {numero_fila} tiene el precio vacío y no se calculará.")
            # Pasamos al siguiente registro porque este precio no se puede convertir.
            continue
        # Intentamos convertir el texto del precio a un número decimal.
        try:
            precio = float(precio_texto)
        # Informamos cuando el valor no representa un número válido.
        except ValueError:
            print(
                f"Aviso: la fila {numero_fila} tiene un precio no numérico "
                f"({precio_texto!r}) y no se calculará."
            )
            # Pasamos al siguiente registro porque este precio no se puede convertir.
            continue
        # Rechazamos valores especiales como infinito o NaN.
        if not math.isfinite(precio):
            print(
                f"Aviso: la fila {numero_fila} tiene un precio no finito "
                f"({precio_texto!r}) y no se calculará."
            )
            # Pasamos al siguiente registro porque no sirve para los cálculos.
            continue
        # Guardamos el equipo junto con su precio ya convertido.
        precios_validos.append((equipo, precio))
    # Devolvemos únicamente los pares con precio utilizable.
    return precios_validos

# Mostramos los datos completos de un equipo.
def mostrar_equipo(equipo: dict[str, str | None]) -> None:
    # Recorremos las columnas para mantener el mismo orden que en el CSV.
    for campo in CAMPOS:
        # Mostramos un texto vacío cuando una celda no tiene valor.
        print(f"  {campo}: {equipo.get(campo) or ''}")

# Mostramos los equipos cuyo estado es Disponible.
def mostrar_disponibles(equipos: list[dict[str, str | None]]) -> None:
    # Seleccionamos los equipos disponibles sin modificar la lista original.
    disponibles = [
        equipo
        for equipo in equipos
        if (equipo.get("estado") or "").strip().casefold() == "disponible"
    ]
    # Indicamos claramente el contenido de la sección.
    print("\nEquipos disponibles:")
    # Informamos cuando no hay equipos que cumplan la condición.
    if not disponibles:
        print("No hay equipos disponibles.")
    # Mostramos todos los campos de cada equipo disponible.
    for equipo in disponibles:
        mostrar_equipo(equipo)

# Mostramos los equipos cuyo precio supera los 500 euros.
def mostrar_superiores_a_500(
    precios_validos: list[tuple[dict[str, str | None], float]],
) -> None:
    # Indicamos claramente el filtro aplicado.
    print("\nEquipos con precio superior a 500 €:")
    # Seguimos la lista de precios previamente convertidos a float.
    encontrados = False
    # Recorremos los equipos junto con su precio numérico.
    for equipo, precio in precios_validos:
        # Mostramos solo los precios estrictamente superiores a 500 euros.
        if precio > 500:
            mostrar_equipo(equipo)
            # Mostramos el precio convertido para que el resultado sea legible.
            print(f"  precio convertido: {precio:.2f} €")
            # Recordamos que se encontró al menos un equipo.
            encontrados = True
    # Informamos cuando ningún precio válido supera el límite.
    if not encontrados:
        print("No hay equipos con precio superior a 500 €.")

# Calculamos y mostramos el valor total de los precios válidos.
def mostrar_valor_total(
    precios_validos: list[tuple[dict[str, str | None], float]],
) -> None:
    # Sumamos los precios válidos, sin incluir valores vacíos o no numéricos.
    valor_total = sum(precio for _, precio in precios_validos)
    # Explicamos si algunos precios quedaron fuera de la suma.
    print(f"\nValor total de los precios válidos del inventario: {valor_total:.2f} €")

# Pedimos un campo obligatorio y repetimos la pregunta mientras esté vacío.
def solicitar_campo(etiqueta: str) -> str:
    # Seguimos preguntando hasta recibir algún texto.
    while True:
        # Quitamos espacios sobrantes al principio y al final.
        valor = input(f"{etiqueta}: ").strip()
        # Devolvemos el dato cuando no está vacío.
        if valor:
            return valor
        # Informamos del motivo por el que hay que volver a intentarlo.
        print("El campo no puede estar vacío.")

# Pedimos un precio y comprobamos que sea un número finito.
def solicitar_precio() -> str:
    # Repetimos la petición hasta obtener un precio válido.
    while True:
        # Leemos el precio como texto para validarlo antes de guardarlo.
        precio_texto = input("precio: ").strip()
        # Intentamos convertir el precio a float.
        try:
            precio = float(precio_texto)
        # Informamos si la conversión falla, incluido el caso de texto vacío.
        except ValueError:
            print("El precio debe ser numérico; vuelve a intentarlo.")
            # Pedimos otro valor sin guardar el registro incompleto.
            continue
        # Comprobamos que el valor se pueda usar en los cálculos del inventario.
        if not math.isfinite(precio):
            print("El precio debe ser un número finito; vuelve a intentarlo.")
            # Pedimos otro valor si se escribió infinito o NaN.
            continue
        # Conservamos el texto original para guardarlo en el CSV.
        return precio_texto

# Añadimos al final del CSV un equipo nuevo sin borrar los registros existentes.
def añadir_equipo(ruta_csv: Path = ARCHIVO_CSV) -> None:
    # Leemos los códigos actuales para impedir duplicados.
    equipos = leer_equipos(ruta_csv)
    # Pedimos un código hasta que sea distinto de todos los existentes.
    while True:
        # Normalizamos el código para evitar duplicados por mayúsculas/minúsculas.
        codigo = solicitar_campo("codigo").upper()
        # Comparamos el nuevo código con los códigos ya guardados.
        codigo_repetido = any(
            (equipo.get("codigo") or "").strip().upper() == codigo
            for equipo in equipos
        )
        # Salimos del bucle cuando el código es único.
        if not codigo_repetido:
            break
        # Explicamos el problema y dejamos que se introduzca otro código.
        print(f"El código {codigo} ya existe; introduce uno diferente.")
    # Solicitamos los demás campos obligatorios del nuevo equipo.
    equipo_nuevo: dict[str, str] = {"codigo": codigo}
    # Pedimos los campos que no tienen una validación especial.
    for campo in ("dispositivo", "marca", "modelo", "ram"):
        equipo_nuevo[campo] = solicitar_campo(campo)
    # Validamos el precio antes de abrir el archivo para escritura.
    equipo_nuevo["precio"] = solicitar_precio()
    # Pedimos los datos restantes del equipo.
    for campo in ("departamento", "estado"):
        equipo_nuevo[campo] = solicitar_campo(campo)
    # Recordamos si el archivo está vacío para decidir si hace falta cabecera.
    escribir_cabecera = not ruta_csv.exists() or ruta_csv.stat().st_size == 0
    # Abrimos el CSV en modo append para conservar todas las filas anteriores.
    with ruta_csv.open("a", encoding="utf-8", newline="") as archivo:
        # DictWriter escribe cada dato bajo la columna correspondiente.
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        # Escribimos la cabecera solo si el archivo no tenía contenido.
        if escribir_cabecera:
            escritor.writeheader()
        # Añadimos el nuevo equipo al final del archivo.
        escritor.writerow(equipo_nuevo)
    # Confirmamos que el registro se ha guardado.
    print(f"Equipo {codigo} añadido correctamente.")

# Buscamos un equipo por código y mostramos todos sus campos si existe.
def buscar_equipo(equipos: list[dict[str, str | None]], codigo: str) -> None:
    # Normalizamos el código escrito para ignorar espacios y diferencias de mayúsculas.
    codigo_buscado = codigo.strip().upper()
    # Buscamos la primera fila cuyo código coincide.
    for equipo in equipos:
        # Comparamos el código solicitado con el registrado en el CSV.
        if (equipo.get("codigo") or "").strip().upper() == codigo_buscado:
            # Indicamos qué equipo se ha localizado.
            print(f"\nEquipo encontrado ({codigo_buscado}):")
            # Mostramos todos sus campos, no solo el código.
            mostrar_equipo(equipo)
            # Terminamos la búsqueda tras encontrar el código.
            return
    # Informamos cuando se ha recorrido el CSV sin encontrar coincidencias.
    print(f"\nNo existe ningún equipo con el código {codigo_buscado}.")

# Ejecutamos las consultas y ofrecemos las operaciones interactivas.
def main() -> None:
    # Leemos el inventario desde la ruta basada en este archivo.
    equipos = leer_equipos()
    # Validamos los precios una vez y reutilizamos los valores en las consultas.
    precios_validos = obtener_precios_validos(equipos)
    # Mostramos los equipos disponibles.
    mostrar_disponibles(equipos)
    # Mostramos los equipos con precio superior al límite.
    mostrar_superiores_a_500(precios_validos)
    # Mostramos el valor económico total calculado.
    mostrar_valor_total(precios_validos)
    # Permitimos añadir un registro nuevo si el usuario lo confirma.
    respuesta = input("\n¿Quieres añadir un equipo? (s/n): ").strip().casefold()
    # Ejecutamos la escritura únicamente cuando se responde afirmativamente.
    if respuesta == "s":
        añadir_equipo()
    # Recargamos los datos para que la búsqueda también vea el equipo recién añadido.
    equipos = leer_equipos()
    # Pedimos el código del equipo que se quiere localizar.
    codigo = solicitar_campo("\nCódigo de equipo para buscar")
    # Mostramos todos los datos del registro encontrado o un mensaje si no existe.
    buscar_equipo(equipos, codigo)

# Ejecutamos el programa solo cuando este archivo se inicia directamente.
if __name__ == "__main__":
    # Llamamos a la función principal del ejercicio.
    main()
