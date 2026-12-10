from entradas import pedir_entrada
from operaciones import hacer_operandos, pedir_operacion2


#Si te sale error es que eres un inutil y no sabes instalar modulos
def main():
    while True:
        num1 = pedir_entrada()
        num2 = pedir_entrada()
        operacion = pedir_operacion2()

        if operacion == 0:
            print("Saliendo del programa")
            break

        resultado = hacer_operandos(num1, num2, operacion)

        if resultado is not None:
            print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()

