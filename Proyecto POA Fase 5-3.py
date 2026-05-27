inventario = [
    ["A001", "Lapicero", 10, 20],
    ["A002", "Cuaderno", 5, 15],
    ["A003", "Borrador", 25, 10],
    ["A004", "Regla", 2, 5],
    ["A005", "Marcador", 8, 12]
]
# Formato: [Código, Nombre, StockActual, StockMínimo]
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    print(f"{nombre}: pedir {cantidad_pedir} unidades")
