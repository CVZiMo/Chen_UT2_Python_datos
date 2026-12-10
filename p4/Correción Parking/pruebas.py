"""
Pruebas del parking (Fase 2 de la ficha).

Ejecuta:  python pruebas.py
Cada prueba debe acabar en OK. Completa las que dicen PENDIENTE.
Pista: usa el parametro `ahora` (segundos) para simular el paso del tiempo.
"""

from decimal import Decimal

from parking import Parking, ParkingError


def prueba_ejemplo():
    """Ejemplo resuelto: primer coche, duplicado y cobro a los 61 segundos."""
    p = Parking()

    # El primer coche va a la plaza 1
    assert p.entrada("1234 abc", ahora=0) == 1

    # La misma matricula escrita de otra forma debe dar error
    try:
        p.entrada("1234ABC", ahora=0)
        assert False, "deberia haber dado error de duplicado"
    except ParkingError:
        pass

    # A los 61 segundos hay que cobrar 2 minutos (redondeo hacia arriba)
    minutos, importe = p.salida("1234ABC", ahora=61)
    assert minutos == 2
    assert float(importe) == 0.10


def prueba_1_minimo_un_minuto():
    """Salir a los 0 segundos cuesta 1 minuto (0,05 euros)."""
    p = Parking()
    p.entrada("1234ABC", ahora=0)
    minutos, importe = p.salida("1234ABC", ahora=0)
    assert minutos == 1, "a los 0 segundos deberia cobrar 1 minuto"
    assert float(importe) == 0.05


def prueba_2_redondeo_hacia_arriba():
    """A los 60 segundos: 1 minuto. A los 60,1 segundos: 2 minutos."""
    p = Parking()

    p.entrada("1111AAA", ahora=0)
    minutos, importe = p.salida("1111AAA", ahora=60)
    assert minutos == 1, "a los 60 segundos deberia cobrar 1 minuto"
    assert float(importe) == 0.05

    p.entrada("2222BBB", ahora=0)
    minutos, importe = p.salida("2222BBB", ahora=60.1)
    assert minutos == 2, "a los 60,1 segundos deberia cobrar 2 minutos"
    assert float(importe) == 0.10


def prueba_3_parking_lleno():
    """Con 20 coches dentro, el 21.o recibe un error de parking lleno."""
    p = Parking()
    for i in range(20):
        p.entrada(f"{i:04d}ABC", ahora=0)

    assert p.libres() == 0, "con 20 coches no deberia quedar ninguna plaza libre"

    try:
        p.entrada("9999ZZZ", ahora=0)
        assert False, "deberia haber dado error de parking lleno"
    except ParkingError:
        pass


def prueba_4_plaza_se_libera():
    """Cuando un coche sale, su plaza queda libre y la usa el siguiente."""
    p = Parking()
    assert p.entrada("1234ABC", ahora=0) == 1
    assert p.libres() == 19

    p.salida("1234ABC", ahora=0)
    assert p.libres() == 20, "la plaza deberia haber quedado libre"
    assert p.plazas[0].esta_libre()

    assert p.entrada("5678DEF", ahora=0) == 1, "el siguiente deberia usar la plaza 1"

    # El coche que ya salio no se puede sacar otra vez
    try:
        p.salida("1234ABC", ahora=0)
        assert False, "deberia haber dado error: ese coche ya salio"
    except ParkingError:
        pass


def prueba_5_recaudacion():
    """Tras varias salidas, la recaudacion es la suma de todos los importes."""
    p = Parking()
    p.entrada("1111AAA", ahora=0)
    p.entrada("2222BBB", ahora=0)
    p.entrada("3333CCC", ahora=0)

    _, importe1 = p.salida("1111AAA", ahora=60)  # 1 minuto  -> 0,05
    _, importe2 = p.salida("2222BBB", ahora=61)  # 2 minutos -> 0,10
    _, importe3 = p.salida("3333CCC", ahora=600)  # 10 minutos -> 0,50

    assert p.recaudacion == importe1 + importe2 + importe3
    assert p.recaudacion == Decimal("0.65")


PRUEBAS = [
    prueba_ejemplo,
    prueba_1_minimo_un_minuto,
    prueba_2_redondeo_hacia_arriba,
    prueba_3_parking_lleno,
    prueba_4_plaza_se_libera,
    prueba_5_recaudacion,
]


if __name__ == "__main__":
    for prueba in PRUEBAS:
        try:
            prueba()
            print("OK        " + prueba.__name__)
        except NotImplementedError:
            print("PENDIENTE " + prueba.__name__)
        except AssertionError as e:
            print("FALLO     " + prueba.__name__ + " -> " + str(e))
        except Exception as e:
            print("ERROR     " + prueba.__name__ + " -> " + str(e))
