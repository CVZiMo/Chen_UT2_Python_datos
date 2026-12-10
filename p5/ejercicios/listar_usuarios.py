# Importamos Path para construir la ruta al archivo de usuarios.
from pathlib import Path

# Construimos la ruta de datos/usuarios.txt con Path.
ruta_usuarios = Path("datos") / "usuarios.txt"

# Abrimos el archivo para leer todos los usuarios guardados.
with open(ruta_usuarios, "r", encoding="utf-8") as archivo:
    usuarios = archivo.readlines()

numero = 1
# Recorremos cada usuario para mostrarlo con su número.
for usuario in usuarios:
    # Separamos el nombre y el departamento usando el punto y coma.
    nombre, departamento = usuario.strip().split(";")
    print(f"{numero}. {nombre} - {departamento}")
    numero = numero + 1

# len() devuelve cuántos usuarios hay en la lista.
print(f"Total de usuarios: {len(usuarios)}")

# Diferencias respecto a la versión anterior:
# - Antes la ruta era el texto "datos\\usuarios.txt"; ahora se construye con Path.
# - Path une las partes de la ruta usando el separador adecuado para el sistema.
# - Esto mejora la claridad y la portabilidad, pero no acelera la lectura del archivo.