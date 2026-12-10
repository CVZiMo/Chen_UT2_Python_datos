# def validar_edad():
#     edad = input("Introduce tu edad: ")

#     if edad < 0:
#         raise ValueError("La edad no puede ser negativa")
#     if edad > 120:
#         raise ValueError("La edad debe ser realista")
#     return edad


# try:
#     edad = validar_edad()
# except ValueError as e:
#     print(f"La edad recibida no es válida: {e}")
# else:
#     print(f"Edad es válida: {edad}")

# SEPARADOR. PRÁCTICA DE SALDO Y TARJETA


def retirar_dinero(saldo, cantidad):
    if cantidad < 0:
        raise ValueError("La cantidad a retirar debe ser mayor a 0")
    if cantidad > saldo:
        raise ValueError("La cantidad a retirar no puede ser mayor al saldo que tengas")
    return saldo - cantidad


saldo = 800

try:
    print("Insertando tajeta...")
    saldo = retirar_dinero(saldo, 90)
except ValueError as e:
    print(f"Operación rechazada: {e}")
else:
    print(f"La cantidad nueva actual es: {saldo}")
finally:
    print("Retirando tarjeta.")

