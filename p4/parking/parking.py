import math
from datetime import datetime

plazas = {}  # clave: matrícula, valor: hora de entrada
maximo_plazas = 20
importe_tiempo = 0.05
recaudacion_total = 0.0


def entrar():
    if len(plazas) >= maximo_plazas:
        print("No hay espacio en este parking para aparcar.")
        return

    registro = (
        input("Introduce la matrícula de tu coche para ocupar una plaza: ")
        .strip()
        .upper()
    )

    if registro == "":
        print("La matrícula no puede estar vacía.")
    elif registro in plazas:
        print("El coche registrado, su matrícula, ya se encuentra estacionado.")
    else:
        plazas[registro] = datetime.now()
        print("El coche ha ocupado una plaza correctamente.")


def salir():
    global recaudacion_total

    matricula = input("Introduce la matrícula del coche que sale: ").strip().upper()

    if matricula not in plazas:
        print("Ese coche no está en el parking.")
        return

    entrada_vehiculo = plazas[matricula]
    salida_vehiculo = datetime.now()
    diferencia_tiempo = salida_vehiculo - entrada_vehiculo
    segundos_diferencia = diferencia_tiempo.total_seconds()
    minutos_diferencia = math.ceil(segundos_diferencia / 60)

    importe = minutos_diferencia * importe_tiempo
    recaudacion_total += importe
    del plazas[matricula]

    print(f"Tiempo estacionado: {minutos_diferencia} minuto(s).")
    print(f"Importe a pagar: {importe:.2f} €")


def mostrar():
    print(f"Plazas ocupadas: {len(plazas)}/{maximo_plazas}")
    for matricula in plazas:
        print("-", matricula)
    print(f"Recaudación total: {recaudacion_total:.2f} €")


def menu():
    opcion = ""
    while opcion != "4":
        print("\n=== PARKING ===")
        print("1. Entrar")
        print("2. Salir")
        print("3. Ver estado del parking")
        print("4. Cerrar")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            entrar()
        elif opcion == "2":
            salir()
        elif opcion == "3":
            mostrar()
        elif opcion == "4":
            print("Parking cerrado.")
        else:
            print("Opción no válida.")
