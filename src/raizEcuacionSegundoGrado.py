from math import sqrt


def raiz_ecuacion_segundo_grado(a, b, c):

    # Caso 1: a no puede ser cero
    if a == 0:
        return None

    # Caso 2: b y c son cero
    if b == 0 and c == 0:
        return 0

    # Caso 3: c es cero
    if c == 0:
        x = 0
        y = -b / a
        return x, y

    # Caso 4: b es cero
    if b == 0:
        resultado = -c / a

        if resultado >= 0:
            x = sqrt(resultado)
            y = -sqrt(resultado)
            return x, y
        else:
            return None

    # Caso 5: calcular el discriminante
    discriminante = b ** 2 - 4 * a * c

    if discriminante < 0:
        return None

    # Calcular las dos soluciones
    x = (-b + sqrt(discriminante)) / (2 * a)
    y = (-b - sqrt(discriminante)) / (2 * a)

    return x, y
