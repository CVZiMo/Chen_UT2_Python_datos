# Se piden operador 1 y 2
# Función para pedir dos operadores
def pedir_entrada():
    while True:
        entrada = input("Introduce un número: ")
        try:
            num = int(entrada)
            return num
        except ValueError:
            print("Has introducido algo que no son números.")
