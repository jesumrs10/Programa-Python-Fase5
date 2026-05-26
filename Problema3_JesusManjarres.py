# -----------------------------------------
# Fase 5 - Evaluación Final POA
# Problema 3: Auditoría de inventario
# Estudiante: Jesus Alfredo Manjarres Sara
# Grupo     : 142
# Programa  : Ingeniería de Sistemas
# Código Fuente: Autoría propia
# -----------------------------------------

# Matriz con información:
# [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A01", "Mouse",       5,  10],
    ["A02", "Teclado",    12,  10],
    ["A03", "Monitor",     3,   8],
    ["A04", "Memoria USB", 20, 15],
    ["A05", "Diadema",     4,   6],
]

# Función para calcular cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0
    return pedido

# Encabezado de la tabla
separador = "+" + "-"*7 + "+" + "-"*16 + "+" + "-"*14 + "+" + "-"*14 + "+" + "-"*22 + "+"

print("\n" + "="*77)
print(" " * 25 + "INFORME DE REABASTECIMIENTO")
print("="*77)
print(separador)
print(f"| {'Código':<5} | {'Artículo':<14} | {'Stock Actual':>12} | {'Stock Mínimo':>12} | {'Cantidad a Solicitar':>20} |")
print(separador)

# Recorrer la matriz
for articulo in inventario:
    codigo       = articulo[0]
    nombre       = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"| {codigo:<5} | {nombre:<14} | {stock_actual:>12} | {stock_minimo:>12} | {cantidad_pedir:>20} |")
    print(separador)

print("\n Proceso finalizado.")