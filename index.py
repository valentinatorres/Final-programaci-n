inventario =[
    ["A001", "Rubor atenea",          20, 50],
    ["A002", "Pestañina trendy",      12, 12],
    ["A003", "Tinta de labios",          80, 40],
    ["A004", "Delineador negro",          2 , 25],
    ["A005", "Base matte atenea",          5, 10],
    ["A006", "Corrector trendy",           2, 20],
    
]

columna_nombre = 1
columna_stock_actual = 2
columna_stock_minimo = 3


def calculo_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual <stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad =0
    return cantidad
    
print("="*50)
print(" lista de pedidos- auditoria de inventario")
print("="*50)
print(f"{'Articulo':<30} {'cantidad a pedir':>16}")
print("-"*50)

si_hay_pedidos= False

for fila in inventario:
    nombre = fila[columna_nombre]
    stock_actual=fila[columna_stock_actual]
    stock_minimo= fila[columna_stock_minimo]
    
    cantidad_de_pedido = calculo_cantidad_a_pedir(stock_actual, stock_minimo)
    
    if cantidad_de_pedido > 0:
       print(f"{nombre:<30} {cantidad_de_pedido:14} ud.")
       si_hay_pedidos = True
       
print("-" *50)
if not si_hay_pedidos:
    print("Todos los artiuclos tienen stock suficiente")
else:
    print("Los articulos anteriores deben ser reabestecidos")
print("="*50)
  
    
    
