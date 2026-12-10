# Importamos csv para convertir los equipos del archivo CSV.
import csv

# Importamos json para leer y guardar archivos JSON.
import json

# Importamos Path para crear rutas independientes de la carpeta de ejecución.
from pathlib import Path

# Importamos Any para indicar que los datos JSON pueden tener distintos tipos.
from typing import Any

# Importamos urlopen para consultar la API de pruebas.
from urllib.error import URLError
from urllib.request import urlopen

# Localizamos la raíz del proyecto desde la carpeta ejercicios/.
BASE_DIR = Path(__file__).resolve().parent.parent
# Guardamos las rutas de los archivos que utiliza este ejercicio.
USUARIOS_PATH = BASE_DIR / "datos" / "usuarios.json"
RESPALDO_API_PATH = BASE_DIR / "datos" / "usuarios_api_respaldo.json"
EQUIPOS_CSV_PATH = BASE_DIR / "datos" / "equipos.csv"
INVENTARIO_JSON_PATH = BASE_DIR / "inventario.json"
# Indicamos la URL pública de datos de prueba con dirección y ciudad.
API_URL = "https://jsonplaceholder.typicode.com/users"

# Leemos un JSON y comprobamos que su contenido sea una lista de objetos.
def leer_lista_json(ruta: Path) -> list[dict[str, Any]]:
    # Abrimos el archivo de texto usando UTF-8.
    with ruta.open("r", encoding="utf-8") as archivo:
        # json.load convierte el texto JSON en datos de Python.
        datos = json.load(archivo)
    # Comprobamos que el nivel principal del JSON sea una lista.
    if not isinstance(datos, list):
        raise ValueError(f"El archivo {ruta} debe contener una lista JSON.")
    # Preparamos una lista con los objetos comprobados.
    elementos: list[dict[str, Any]] = []
    # Revisamos cada elemento para detectar una estructura incorrecta.
    for numero, elemento in enumerate(datos, start=1):
        # Cada elemento debe ser un objeto JSON, que Python representa como dict.
        if not isinstance(elemento, dict):
            raise ValueError(f"El elemento {numero} de {ruta} no es un objeto JSON.")
        # Añadimos el objeto después de validar su tipo.
        elementos.append(elemento)
    # Devolvemos los objetos que se pueden utilizar.
    return elementos

# Mostramos solo los usuarios cuyo campo activo tiene el valor true.
def mostrar_usuarios_activos(usuarios: list[dict[str, Any]]) -> None:
    # Indicamos el contenido de la lista que se va a mostrar.
    print("Usuarios activos:")
    # Empezamos sin asumir que habrá usuarios activos.
    hay_activos = False
    # Recorremos todos los usuarios leídos del archivo.
    for usuario in usuarios:
        # Solo mostramos el registro si activo es el booleano True.
        if usuario.get("activo") is True:
            print(
                f"- {usuario['nombre']} | {usuario['departamento']} | "
                f"{usuario['correo']}"
            )
            # Recordamos que se encontró al menos un usuario activo.
            hay_activos = True
    # Informamos cuando la lista no contiene usuarios activos.
    if not hay_activos:
        print("No hay usuarios activos.")

# Guardamos los usuarios conservando caracteres y una sangría legible.
def guardar_usuarios(usuarios: list[dict[str, Any]], ruta: Path = USUARIOS_PATH) -> None:
    # Abrimos el JSON en modo escritura y usamos la codificación UTF-8.
    with ruta.open("w", encoding="utf-8") as archivo:
        # indent=4 ordena el contenido y ensure_ascii=False conserva las tildes.
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)
        # Añadimos un salto de línea final para facilitar la lectura del archivo.
        archivo.write("\n")

# Pedimos por teclado los datos y añadimos un usuario al JSON.
def añadir_usuario(usuarios: list[dict[str, Any]], ruta: Path = USUARIOS_PATH) -> None:
    # Pedimos el nombre y departamento sin aceptar campos vacíos.
    nombre = solicitar_texto("Nombre")
    departamento = solicitar_texto("Departamento")
    correo = solicitar_texto("Correo")
    # Preguntamos si el usuario nuevo debe aparecer como activo.
    while True:
        # Aceptamos respuestas sencillas en español.
        respuesta = input("¿Está activo? (s/n): ").strip().casefold()
        # Convertimos la respuesta afirmativa a un booleano.
        if respuesta in ("s", "si"):
            activo = True
            break
        # Convertimos la respuesta negativa a un booleano.
        if respuesta in ("n", "no"):
            activo = False
            break
        # Informamos del formato esperado antes de repetir la pregunta.
        print("Escribe s o n.")
    # Construimos un diccionario con los cuatro campos solicitados.
    usuario_nuevo = {
        "nombre": nombre,
        "departamento": departamento,
        "correo": correo,
        "activo": activo,
    }
    # Añadimos el usuario al final de la lista que ya se había leído.
    usuarios.append(usuario_nuevo)
    # Guardamos la lista completa para conservar los registros anteriores.
    guardar_usuarios(usuarios, ruta)
    # Confirmamos que el nuevo usuario se ha guardado.
    print(f"Se ha añadido a {nombre} en {ruta}.")

# Pedimos un texto obligatorio y repetimos la pregunta si queda vacío.
def solicitar_texto(etiqueta: str) -> str:
    # Repetimos la petición hasta obtener una respuesta no vacía.
    while True:
        # Quitamos espacios que no formen parte del dato.
        valor = input(f"{etiqueta}: ").strip()
        # Devolvemos el texto cuando contiene algún carácter.
        if valor:
            return valor
        # Informamos por qué hay que volver a introducir el dato.
        print("Este campo no puede estar vacío.")

# Validamos la estructura de usuarios que llega desde la API o el respaldo.
def validar_usuarios_api(datos: Any) -> list[dict[str, Any]]:
    # La respuesta esperada es una lista de objetos.
    if not isinstance(datos, list):
        raise ValueError("La respuesta de usuarios debe ser una lista JSON.")
    # Preparamos una lista para los usuarios que tengan los datos necesarios.
    usuarios: list[dict[str, Any]] = []
    # Comprobamos los campos que se utilizarán en la salida.
    for numero, usuario in enumerate(datos, start=1):
        # Cada elemento de la respuesta debe ser un objeto.
        if not isinstance(usuario, dict):
            raise ValueError(f"El usuario {numero} de la respuesta no es un objeto.")
        # La ciudad debe estar dentro de un objeto address.
        direccion = usuario.get("address")
        # Informamos de una estructura incompleta en vez de ocultarla.
        if (
            not isinstance(usuario.get("name"), str)
            or not isinstance(usuario.get("email"), str)
            or not isinstance(direccion, dict)
            or not isinstance(direccion.get("city"), str)
        ):
            raise ValueError(f"El usuario {numero} no incluye nombre, correo y ciudad.")
        # Guardamos el objeto solo después de comprobar todos los campos usados.
        usuarios.append(usuario)
    # Devolvemos la lista validada para poder mostrar sus campos.
    return usuarios

# Descargamos los usuarios y usamos el respaldo cuando falla la conexión.
def obtener_usuarios_api(
    url: str = API_URL,
    ruta_respaldo: Path = RESPALDO_API_PATH,
) -> list[dict[str, Any]]:
    # Intentamos solicitar los datos al servicio público de pruebas.
    try:
        # El tiempo límite evita que el programa espere indefinidamente.
        with urlopen(url, timeout=5) as respuesta:
            # Convertimos el cuerpo JSON descargado a objetos de Python.
            datos = json.loads(respuesta.read().decode("utf-8"))
    # Si hay un error de red, usamos el archivo local de respaldo.
    except (URLError, TimeoutError) as error:
        # Hacemos visible el fallo y el origen de los datos alternativos.
        print(f"No se pudo conectar con la API ({error}); se usará el respaldo.")
        # Leemos el JSON de respaldo y comprobamos sus campos.
        return validar_usuarios_api(leer_lista_json(ruta_respaldo))
    # Validamos también la respuesta recibida por red.
    return validar_usuarios_api(datos)

# Mostramos nombre, correo y ciudad de cada usuario recibido.
def mostrar_usuarios_api(usuarios: list[dict[str, Any]]) -> None:
    # Indicamos de dónde proceden los datos que se muestran.
    print("\nUsuarios de la API o del archivo de respaldo:")
    # Recorremos todos los objetos que ya tienen los campos necesarios.
    for usuario in usuarios:
        # address es un objeto anidado y city está dentro de ese objeto.
        ciudad = usuario["address"]["city"]
        # Mostramos solo los tres campos solicitados en el ejercicio.
        print(f"- {usuario['name']} | {usuario['email']} | {ciudad}")

# Convertimos los equipos CSV a objetos JSON con ram y precio numéricos.
def convertir_equipos_a_json(
    ruta_csv: Path = EQUIPOS_CSV_PATH,
    ruta_json: Path = INVENTARIO_JSON_PATH,
) -> int:
    # Preparamos la lista completa antes de escribir para no crear resultados parciales.
    inventario: list[dict[str, Any]] = []
    # Abrimos el CSV con UTF-8 y el modo de nueva línea recomendado.
    with ruta_csv.open("r", encoding="utf-8", newline="") as archivo:
        # DictReader convierte cada fila en un diccionario asociado a las cabeceras.
        lector = csv.DictReader(archivo)
        # Comprobamos que existan las columnas necesarias para la conversión.
        campos_necesarios = {
            "codigo",
            "dispositivo",
            "marca",
            "modelo",
            "ram",
            "precio",
            "departamento",
            "estado",
        }
        # Informamos de cabeceras ausentes antes de procesar los registros.
        if lector.fieldnames is None or not campos_necesarios.issubset(lector.fieldnames):
            raise ValueError("El CSV no contiene todas las columnas esperadas.")
        # Empezamos en la fila 2 porque la fila 1 contiene las cabeceras.
        for numero_fila, equipo in enumerate(lector, start=2):
            # Una fila con más celdas que cabeceras no se puede convertir sin corregirla.
            if equipo.get(None) is not None:
                raise ValueError(
                    f"La fila {numero_fila} del CSV tiene campos extra "
                    f"({equipo[None]!r}); no se ha escrito el JSON."
                )
            # Convertimos las dos columnas que deben ser numéricas.
            try:
                ram = int(equipo["ram"])
                precio = float(equipo["precio"])
            # Indicamos la fila concreta si sus valores no son números válidos.
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"La fila {numero_fila} tiene una RAM o un precio no numérico."
                ) from error
            # Creamos un objeto con texto conservado y valores numéricos convertidos.
            inventario.append(
                {
                    "codigo": equipo["codigo"],
                    "dispositivo": equipo["dispositivo"],
                    "marca": equipo["marca"],
                    "modelo": equipo["modelo"],
                    "ram": ram,
                    "precio": precio,
                    "departamento": equipo["departamento"],
                    "estado": equipo["estado"],
                }
            )
    # Escribimos la lista solo después de validar todas las filas del CSV.
    with ruta_json.open("w", encoding="utf-8") as archivo:
        # Guardamos los objetos en JSON con sangría y caracteres legibles.
        json.dump(inventario, archivo, indent=4, ensure_ascii=False)
        # Añadimos un salto de línea al final del archivo generado.
        archivo.write("\n")
    # Devolvemos el número de equipos convertidos para mostrarlo al usuario.
    return len(inventario)

# Ejecutamos las prácticas del bloque cuando se inicia este archivo.
def main() -> None:
    # Leemos el JSON inicial con los cuatro usuarios de ejemplo.
    usuarios = leer_lista_json(USUARIOS_PATH)
    # Mostramos únicamente los registros cuyo campo activo es true.
    mostrar_usuarios_activos(usuarios)
    # Preguntamos si se quiere añadir otro usuario en esta ejecución.
    respuesta = input("\n¿Quieres añadir un usuario? (s/n): ").strip().casefold()
    # Guardamos el nuevo registro solo si la respuesta es afirmativa.
    if respuesta in ("s", "si"):
        añadir_usuario(usuarios)
    # Intentamos convertir el inventario y mostramos el error si el CSV no es válido.
    try:
        cantidad = convertir_equipos_a_json()
    # El error explica la fila o columna incorrecta y no oculta datos.
    except ValueError as error:
        print(f"No se ha convertido el inventario: {error}")
    # Informamos del resultado cuando la conversión se completó.
    else:
        print(f"Se han convertido {cantidad} equipos en {INVENTARIO_JSON_PATH}.")
    # Descargamos la lista de prueba o leemos el respaldo si no hay conexión.
    usuarios_api = obtener_usuarios_api()
    # Mostramos los campos pedidos del resultado de la API o del respaldo.
    mostrar_usuarios_api(usuarios_api)

# Ejecutamos main solo cuando se inicia este archivo directamente.
if __name__ == "__main__":
    # Iniciamos el recorrido interactivo del bloque.
    main()
