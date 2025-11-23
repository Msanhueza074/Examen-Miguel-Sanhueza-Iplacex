def procesar(nombre, edad, cantidad):
    precio = 9000  # precio por tarro de pintura

    # Convertir a números
    edad = int(edad)
    cantidad = int(cantidad)

    total_sin_descuento = cantidad * precio
    descuento = 0

    # Reglas de descuento
    if edad >= 18 and edad <= 30:
        descuento = 0.15   # 15%
    elif edad > 30:
        descuento = 0.25   # 25%
    # menores de 18 → 0%

    total_con_descuento = total_sin_descuento - (total_sin_descuento * descuento)

    return {
        "nombre": nombre,
        "total_sin_descuento": total_sin_descuento,
        "descuento": int(descuento * 100),  # mostrar en porcentaje
        "total_con_descuento": int(total_con_descuento)
    }
