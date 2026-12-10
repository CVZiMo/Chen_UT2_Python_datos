import entradas


def pedir_operacion():
    print("Escoge una opción: ")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    operacion = input("Introduce el número de la operación que deseas realizar: ")

    a = entradas()
    b = entradas()

    if operacion == "1":
        return a + b
    elif operacion == "2":
        return a - b
    elif operacion == "3":
        return a * b
    elif operacion == "4":
        if b == 0:
            print("Error: No se puede dividir entre cero.")
            return None
        else:
            return a / b
    elif operacion >= 5 or operacion <= 0:
        print("No está dentro del rango aceptable. Cerrando.")

    return operacion


def pedir_operacion2():
    seleccion = input(
        "Escoge, del 1 al 4, si quieres sumar, restar, multiplicar o dividir (0 para cancelar): "
    )
    try:
        seleccion = int(seleccion)
        if 0 <= seleccion <= 4:
            return seleccion
        else:
            print("has introducido un valor invalido, inutil")
    except ValueError:
        print("Has introducido letras, anormal")


def hacer_operandos(num1, num2, operacion):
    if operacion == 1:
        return num1 + num2
    elif operacion == 2:
        return num1 - num2
    elif operacion == 3:
        return num1 * num2
    elif operacion == 4:
        if num2 == 0:
            error = print("No es posible dividir entre 0. DUH")
            return error
        else:
            return num1 / num2
