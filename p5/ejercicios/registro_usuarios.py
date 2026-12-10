# Importamos Path para construir la ruta al archivo de usuarios.
from pathlib import Path

# Pedimos los datos del usuario por consola.
nombre = input("Nombre: ")
departamento = input("Departamento: ")

# Construimos la ruta de datos/usuarios.txt con Path.
ruta_usuarios = Path("datos") / "usuarios.txt"

# Abrimos el archivo en modo "a" para añadir el usuario sin borrar los anteriores.
with open(ruta_usuarios, "a", encoding="utf-8") as archivo:
    # Guardamos un usuario por línea, separando el nombre y el departamento con ";".
    archivo.write(f"{nombre};{departamento}\n")

print("Usuario guardado.")

# Diferencias respecto a la versión anterior:
# - Antes la ruta era el texto "datos\\usuarios.txt"; ahora se construye con Path.
# - Path une las partes de la ruta usando el separador adecuado para el sistema.
# - Esto mejora la claridad y la portabilidad, pero no acelera la escritura.