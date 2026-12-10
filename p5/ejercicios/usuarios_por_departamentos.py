# Importamos Path para construir la ruta al archivo de usuarios.
from pathlib import Path

# Creamos un diccionario vacío para guardar cada departamento y su cantidad.
usuarios_por_departamento = {}

# Construimos la ruta de datos/usuarios.txt con Path.
ruta_usuarios = Path("datos") / "usuarios.txt"

# Abrimos el archivo para leer los usuarios, uno por uno.
with open(ruta_usuarios, "r", encoding="utf-8") as archivo:
    for usuario in archivo:
        # Separamos el nombre y el departamento usando el punto y coma.
        nombre, departamento = usuario.strip().split(";")

        # Si el departamento ya está en el diccionario, sumamos uno.
        if departamento in usuarios_por_departamento:
            usuarios_por_departamento[departamento] += 1
        # Si es la primera vez, lo añadimos con una cantidad de uno.
        else:
            usuarios_por_departamento[departamento] = 1

# Mostramos cada departamento y el total de usuarios que tiene.
for departamento, total in usuarios_por_departamento.items():
    print(f"{departamento}: {total}")

# Diferencias respecto a la versión anterior:
# - Antes la ruta era el texto "datos\\usuarios.txt"; ahora se construye con Path.
# - Path une las partes de la ruta usando el separador adecuado para el sistema.
# - Esto mejora la claridad y la portabilidad, pero no hace más rápido el conteo.