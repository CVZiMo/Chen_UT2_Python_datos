estado_calculadora = True

# Un estado base para que el while tenga una condición simple de tomar de salida

while estado_calculadora:
    operando_uno = float(input("Introduce el primer operador: "))
    operando_dos = float(input("Introduce el segundo operador: "))

    seleccion = int(
        input(
            "Escoge, del 1 al 4, si quieres sumar, restar, multiplicar o dividir (0 para cancelar): "
        )
    )

    if seleccion == 1:
        print(operando_uno + operando_dos)
    elif seleccion == 2:
        print(operando_uno - operando_dos)
    elif seleccion == 3:
        print(operando_uno * operando_dos)
    elif seleccion == 4:
        # Prevención de dividir entre 0 si el usuario es un poco retrasado
        if operando_dos == 0:
            print("No es posible dividir entre 0. DUH")
        else:
            print(operando_uno / operando_dos)
    elif seleccion == 0:
        # Indicador del estado de la calculadora, al introducir un 0 se establece el estado de la calculadora como Falso, terminando el While
        print("Saliendo del programa")
        estado_calculadora = False
    else:
        # En caso de introducir algo más que no sea de un 4
        print(
            "Algo ha salido mal. Has introducir un operando que no estaba listado. DUH"
        )
