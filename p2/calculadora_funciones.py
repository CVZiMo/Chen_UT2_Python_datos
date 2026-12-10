def pedir_entrada():
    while True:
        entrada = input("Introduce un número: ")
        try:
            num = int(entrada)
            return num
        except ValueError:
            print("Has introducido algo que no son números.")


def pedir_operacion():
    while True:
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
            raise ZeroDivisionError("no puede dividirse entre 0")
        return num1 / num2
    else:
        print("El resultado es {operacion}")


def main():
    while True:
        num1 = pedir_entrada()
        num2 = pedir_entrada()
        operacion = pedir_operacion()

        if operacion == 0:
            print("Saliendo del programa")
            break

        resultado = hacer_operandos(num1, num2, operacion)

        if resultado is not None:
            print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
