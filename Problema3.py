# Fase 5 - Fundamentos de Programación
# Problema 3: Control de inventario y reabastecimiento
# Ejemplo de apoyo para estudiar, probar y adaptar.

def leer_entero(mensaje, minimo=0):
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= minimo:
                return numero
        except ValueError:
            pass
        print(f"Ingrese un número entero mayor o igual a {minimo}.")


def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    inventario = []
    print("CONTROL DE INVENTARIO")
    cantidad = leer_entero("Cantidad de artículos (mínimo 5): ", 5)

    # Cada fila guarda: código, nombre, stock actual y stock mínimo.
    for i in range(cantidad):
        print(f"\nArtículo {i + 1}")
        codigo = input("Código: ").strip()
        nombre = input("Nombre: ").strip()
        actual = leer_entero("Stock actual: ")
        minimo = leer_entero("Stock mínimo requerido: ")
        inventario.append([codigo, nombre, actual, minimo])

    # Recorrer la matriz y mostrar la cantidad solicitada por artículo.
    print("\nINFORME DE REABASTECIMIENTO")
    print(f"{'Artículo':<22} {'Cantidad a pedir':>17}")
    for codigo, nombre, actual, minimo in inventario:
        pedir = cantidad_a_pedir(actual, minimo)
        print(f"{nombre:<22} {pedir:>17}")


if __name__ == "__main__":
    main()
