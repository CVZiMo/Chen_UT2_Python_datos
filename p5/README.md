# Proyecto 5: gestión de equipos

Proyecto de aprendizaje para practicar el trabajo con datos en Python. El objetivo es aprender a:

- **Guardar** datos en archivos.
- **Recuperar** datos guardados para volver a utilizarlos.
- **Enseñar** la información de forma clara en la consola.
- **Transformar** los datos, por ejemplo, filtrarlos, ordenarlos o calcular resultados.

Como punto de partida se utiliza `datos/equipos.csv`, un archivo con información de equipos informáticos.

## Estructura del proyecto

```text
p5/
├── datos/
│   └── equipos.csv       # Datos de partida
├── ejercicios/           # Ejercicios del proyecto
├── resultados/           # Archivos generados al ejecutar el programa
├── .venv/                # Entorno virtual (se crea localmente)
├── requirements.txt      # Dependencias de Python
└── README.md
```

El programa principal se puede crear en la raíz del proyecto como `main.py`. Desde ahí se podrán leer los datos de `datos/equipos.csv`, transformarlos y mostrar o guardar los resultados. La carpeta `resultados/` está pensada para los archivos generados y no se incluye en el control de versiones.

## Explorador de archivos (Bloque 1)

El ejercicio `ejercicios/Bloque01_explorador_archivos.py` comprueba la carpeta `datos/`, muestra sus archivos y tamaños, e invita a filtrar por `.csv` o `.json`. Usa `BASE_DIR` para localizar el proyecto desde el propio archivo, así que también puede ejecutarse desde otra carpeta indicando la ruta del script.

Desde la raíz del proyecto, ejecútalo así:

```powershell
python .\ejercicios\Bloque01_explorador_archivos.py
```

## Gestión de equipos CSV (Bloque 4)

El ejercicio `ejercicios/Bloque04_gestion_equipos.py` lee `datos/equipos.csv` con
`DictReader`, muestra los equipos disponibles y los que superan los 500 €, y calcula
el valor total. Los precios vacíos o no numéricos se notifican y no se incluyen en
los cálculos. También permite añadir equipos con `DictWriter` en modo append,
validando el precio y que el código no esté repetido, y buscar por código.

Desde la raíz del proyecto, ejecútalo así:

```powershell
python .\ejercicios\Bloque04_gestion_equipos.py
```

## Usuarios y JSON (Bloque 5)

El ejercicio `ejercicios/Bloque05_usuarios_json.py` lee `datos/usuarios.json` y
muestra los usuarios activos. Permite añadir otro usuario conservando el formato
JSON legible, convierte `datos/equipos.csv` en `inventario.json` con `ram` y
`precio` numéricos, y consulta usuarios de JSONPlaceholder. Si la API no está
disponible, utiliza `datos/usuarios_api_respaldo.json`. Antes de escribir el
inventario valida las filas del CSV y avisa si encuentra datos malformados.

Desde la raíz del proyecto, ejecútalo así:

```powershell
python .\ejercicios\Bloque05_usuarios_json.py
```

## Análisis con pandas (Bloque 6)

`ejercicios/Bloque06_analisis_equipos.py` muestra un resumen de `datos/equipos.csv`,
calcula precios con IVA y exporta los usuarios activos. Los archivos generados se
guardan en `resultados/`. Si el CSV contiene filas con campos extra, avisa y las
omite del análisis.

```powershell
python .\ejercicios\Bloque06_analisis_equipos.py
```

## Inventario Excel (Bloque 7)

`ejercicios/Bloque07_inventario_excel.py` filtra los equipos disponibles de
`datos/inventario.xlsx`, calcula su valor total y genera
`resultados/informe.xlsx` con las hojas `Inventario` y `Resumen`.

```powershell
python .\ejercicios\Bloque07_inventario_excel.py
```

## Limpieza de datos (Bloque 8)

`ejercicios/Bloque08_limpieza_equipos.py` cuenta valores duplicados y nulos,
normaliza las marcas, convierte los precios y genera `resultados/equipos_limpio.csv`
y `resultados/incidencias.csv`. Conserva solo la primera copia de una fila duplicada
exacta y registra esa eliminación en el informe de incidencias.

```powershell
python .\ejercicios\Bloque08_limpieza_equipos.py
```

## Consultas y resúmenes (Bloque 9)

`ejercicios/Bloque09_resumen_equipos.py` permite consultar equipos por marca y RAM,
ordena la unión de esos resultados para mostrar los tres más caros y calcula
resúmenes por departamento, marca y estado. Exporta cada resumen a CSV y todas
las tablas a hojas separadas de `resultados/resumen_bloque09.xlsx`.

```powershell
python .\ejercicios\Bloque09_resumen_equipos.py
```

## Requisitos

- Python 3.11 o superior.
- PowerShell en Windows (los comandos siguientes están escritos para PowerShell).

## Puesta en marcha

Abre PowerShell en la carpeta del proyecto y sigue estos pasos:

1. **Crea un entorno virtual** para mantener aisladas las dependencias del proyecto:

   ```powershell
   py -3.11 -m venv .venv
   ```

   Si ya existe la carpeta `.venv`, puedes conservarla y pasar al siguiente paso.

2. **Activa el entorno virtual**:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   Cuando esté activo, normalmente verás `(.venv)` al principio de la línea de comandos.

   Si PowerShell bloquea la activación, puedes permitirla solo durante la sesión actual:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

3. **Instala las dependencias** declaradas en `requirements.txt`:

   ```powershell
   python -m pip install -r requirements.txt
   ```

   Se instalan `pandas` y `openpyxl`, necesarios para los ejercicios de análisis y Excel.

4. **Ejecuta el programa** desde la raíz del proyecto:

   ```powershell
   python main.py
   ```

   Este comando estará disponible cuando se cree `main.py`. Si el programa tiene otro nombre, sustituye `main.py` por el nombre del archivo correspondiente.

5. **Al terminar**, puedes salir del entorno virtual:

   ```powershell
   deactivate
   ```

## Recorrido de aprendizaje

1. Leer el CSV de equipos y recuperar sus registros.
2. Mostrar los registros o una selección de ellos en la consola.
3. Transformar los datos, por ejemplo, filtrando por departamento o estado.
4. Guardar los resultados en archivos dentro de `resultados/`.

Para mantener la compatibilidad con el curso, usa Python 3.11 o superior, `pathlib` para trabajar con rutas y abre los archivos de texto indicando `encoding="utf-8"`.