# Fase 5 - Evaluacion Final POA
# Curso: Fundamentos de Programacion (213022) - UNAD
# Estudiante: Miguel Arturo Fontecha Polanco
# Problema 3: Reabastecimiento de inventario
#
# La matriz guarda por cada fila:
# [Codigo del articulo, Nombre del articulo, Stock actual, Stock minimo requerido]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un articulo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe(inventario):
    """Recorre la matriz y muestra la cantidad a pedir de cada articulo."""
    print("=" * 62)
    print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Codigo':<8}{'Articulo':<20}{'Actual':>8}{'Minimo':>8}{'A pedir':>10}")
    print("-" * 62)

    total_unidades = 0
    articulos_por_pedir = 0

    for fila in inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        if cantidad > 0:
            articulos_por_pedir += 1
            total_unidades += cantidad

        print(f"{codigo:<8}{nombre:<20}{stock_actual:>8}{stock_minimo:>8}{cantidad:>10}")

    print("-" * 62)
    print(f"Articulos que necesitan reabastecimiento: {articulos_por_pedir}")
    print(f"Total de unidades a solicitar: {total_unidades}")
    print("=" * 62)


def main():
    # Matriz de inventario con 6 articulos
    inventario = [
        ["A001", "Arroz 500 g", 12, 30],
        ["A002", "Aceite 1 L", 25, 20],
        ["A003", "Azucar 1 kg", 8, 15],
        ["A004", "Cafe 250 g", 40, 40],
        ["A005", "Sal 500 g", 3, 10],
        ["A006", "Leche 1 L", 50, 35],
    ]

    mostrar_informe(inventario)


main()
