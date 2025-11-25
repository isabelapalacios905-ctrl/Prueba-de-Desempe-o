#Diccionarios para almacenar productos y ventas
productos = {}
ventas = []
#Funcion para agregar productos al inevntario 
def agregar_producto(titulo,autor,categoria,precio,cantidad):
    productos[titulo]= {
      'autor':autor,
      'categoria':categoria,
      'precio':precio,
      'cantidad':cantidad
    }
    print(f"producto{titulo}agregado al inventario.")
# Funcion para registrar ventas 
def registrar_venta(cliente,producto,cantidad,fecha,descuento=0):
    if producto in producto:
        if productos[producto]['cantidad']>= cantidad:
            productos[producto]['cantidad']-= cantidad
            ventas.append({
              'clientes':cliente,
              'producto':producto,
              'cantidad':cantidad
              'fecha':fecha
              'descuento':descuento   
            })
            print(f"Venta de {cantidad}unidades de {producto}regristada para {cliente}.")
        else:
            print(f"el producto{producto}no existe en el inventraio")
# Funcion para mostar el top 3 de productos mas vendidos 
def top_3_productos_mas_vendidos():
    ventas_por_producto ={}

    for venta in ventas:
      producto = venta['producto']
      ventas_por_producto[producto]=ventas_por_producto.get(producto,0)+ venta['cantidad']
      productos_ordenados =
    sorted(ventas_por_producto.items(),key=lambda x:x[1],reverse=True)  
    print("Top 3 productos mas vendidos:")
    for i in range(min(3,len(productos_ordenados))):
        print(f"{i+1}. {productos_ordenados[i][0]}-{productos_ordenados[i][1]}unidades")
# Funcion para generar resporte de ventas por autor
def reporte_ventas_por_autor():
    ventas_por_autor = {}

    for venta in ventas:
        producto = venta['producto']
        autor = productos['producto']['autor']
        ventas_por_autor[autor] 
    ventas_por_autor.get(autor,0)+venta['cantidad']  
    print("ventas totales por autor.")    
    for autor,cantidad in ventas_por_autor.items():
        print(f"{autor}:{cantidad}unidades")
# Funcion para calcular los ingresos toatles (brutos y netos)
def calcular_ingresos():
    ingreso_bruto = 0
    ingreso_neto = 0
    for venta in ventas:
        producto = venta['producto']
        cantidad = venta['cantidad']
        precio = producto[producto]['precio']
        
        descuento = venta['descuento']
        ingreso_bruto += precio * cantidad
        ingreso_neto +=  precio * cantidad
        (1- descuento/100)
    print(f"ingreso bruto: $ {ingreso_bruto:.2f}")    
    print(f"ingreso neto(con descuento): $ {ingreso_neto:.2f}")
# Funcion para validar la cantidad ingresada
def validar_cantidad(cantidad):
    return cantidad > 0 and isinstance(cantidad,int)
# Fumcion para validar el precio de un producto 
def validar_precio(precio):
    return precio > 0 
# Menu principal del programa 
def menu():
    while True: 
        print("|n selecciona una opcion:")
        print("1.Afrefar Producto")
        print("2.Regristar Venta") 
        print("3.Mostrar Top 3 de preductos mas vendidos")
        print("4.Generar Resporte de Ventas por Autor")  
        print("5.Calcular Ingreso Neto y Bruto")
        print("salir")

        opcion = input("opcion")
        if opcion == "1":
           titulo = input("titulo producto")
           autor = input ("autor del producto")
           categoria = input("categoria del producto")
           precio = float(input("porecio del producto.")) 
           cantidad = int(input("cantidad en stock:"))
           if validar_precio(precio)and validar_cantidad(cantidad):
               agregar_producto(titulo,autor,categoria,precio,cantidad)
           else:
                print("precio o cantidad invalidos")

        elif opcion == "2":
        
         cliente = input("producto vendido:")  
        producto = input("producto vendido:") 
        cantidad = int(input("cantidad: "))
        fecha = input("fecha de la venta (DD/MM/YYYY):")
        descuento =
float(input("descuento(si aplica, 0 si no):"))

if validar_cantidad(cantidad):
    registrar_venta(cliente,producto,cantidad,fecha,descuento)
else:
    print("cantidad invalida.")
elif opcion ==    


