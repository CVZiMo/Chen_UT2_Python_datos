sala = []
asiento = "L"


def crear_sala():  # pido parámetros para establecer el tamaño de la sala.
    filas = 12
    columnas = 20

    for inicializar in range(filas):
        sala.append([asiento] * columnas)
        # Recorriendo el array (la sala), le establecemos por espacio (asiento) si está libre o no, que en este caso inicial, todas estás libres (L) por cada columna que alla

    # Crear un espacio vacio para las filas 10, 11 y 12 creando dos columnas. Tambien para la columna izquierda  filas 1 al 7 y columnas 1, 2, 3, esté igual vacío
    for fila in range(filas):
        for columnas in range(9, 12):
            sala[fila][columnas] = " "

    for fila in range(7):
        for columnas in range(3):
            sala[fila][columnas] = " "

    return sala


# Para reservar un asiento dentro de la sala, y luego devolver la sala con el asiento reservado, si se llama de nuevo, debe mostrarse que la sala ya tiene el asiento reservado anteriormente


def mostrar():
    print(" ")
    for i in sala:
        print(i)


# si se escoge un asiento que ya estaba reservado, salte un mensaje de estar ya reservado y mostrar la sala de nuevo para que escoja de vuelta un asiento.
def reservar():
    print("¿Qué asiento dentro de la sala quieres reservar?")

    seguir = True

    while seguir:
        mostrar()
        print("Escoge una sala que reservar: ")

        try:
            fila = int(input("Fila (1-12): "))
            columna = int(input("Columna (1-20): "))
        except ValueError:
            print("Introduce solo números.")
            continue

        if fila < 1 or fila > len(sala) or columna < 1 or columna > len(sala[0]):
            print("Ese asiento no existe.")
        elif sala[fila - 1][columna - 1] == " ":
            print("Ahí no hay asiento.")
        else:
            sala[fila - 1][columna - 1] = "X"
            print("Se ha reservado el asiento correctamente")
            mostrar()

        respuesta = False
        while not respuesta:
            try:
                confirmar = int(
                    input(
                        "Si quieres seguir, introduce 0 para reservar un asiento más o 1 para cerrar: "
                    )
                )
                if confirmar == 0:
                    respuesta = True
                elif confirmar == 1:
                    respuesta = True
                    seguir = False
                elif confirmar < 0 or confirmar > 1:
                    print("Parámetros inválidos.")
                    continue
            except ValueError:
                print("Introduce solo números.")
                continue

    return sala


crear_sala()
reservar()
