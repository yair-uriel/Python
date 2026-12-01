# 1. Mostramos el encabezado del sistema de inventario
print("=========================================\n   GESTOR DE INVENTARIO GAMER 1.0\n=========================================\n")


# 2. TUPLA: Definimos las categorías oficiales entre paréntesis (). No se pueden modificar después.
categorias_oficiales = ("Consolas", "Videojuegos", "Accesorios")
print(f"Categorías oficiales del sistema: {categorias_oficiales}\n")


# 3. LISTA: Creamos una lista entre corchetes [] con los nombres de los productos en tienda
productos = ["PlayStation 5", "Zelda Tears of the Kingdom", "Control DualSense"]


# 4. DICCIONARIOS: Usamos llaves {} para asociar cada producto (clave) con su precio y su stock (valores)
precios = {
    "PlayStation 5": 500.00,
    "Zelda Tears of the Kingdom": 70.00,
    "Control DualSense": 75.00
}


stock = {
    "PlayStation 5": 4,
    "Zelda Tears of the Kingdom": 12,
    "Control DualSense": 0  # Este producto está agotado para probar la lógica booleana
}


# 5. Mostramos la lista inicial de productos al usuario
print(f"Catálogo actual ({len(productos)} productos): {productos}\n")


# 6. Solicitamos los datos de un nuevo producto para demostrar cómo mutan las listas y diccionarios
print("--- AGREGAR NUEVO PRODUCTO ---")
nuevo_producto = input("Nombre del nuevo producto: ")
nuevo_precio = float(input("Precio del producto ($): "))
nuevo_stock = int(input("Cantidad inicial en bodega: "))


# 7. Agregamos el nombre a la lista con .append() y registramos clave-valor en ambos diccionarios
productos.append(nuevo_producto)
precios[nuevo_producto] = nuevo_precio
stock[nuevo_producto] = nuevo_stock


# 8. Pedimos al usuario que consulte uno de los productos de la lista actualizada
print("\n--- CONSULTA DE DISPONIBILIDAD ---")
print(f"Lista actualizada: {productos}")
consulta = input("Escribe el nombre exacto del producto que deseas revisar: ")


# 9. BOOLEANOS: Evaluamos con 'in' si el producto existe en nuestro diccionario de precios (True o False)
existe_en_catalogo = consulta in precios


# 10. Obtenemos los valores usando .get() para evitar errores si el usuario escribe un producto que no existe
# Si no existe, .get() devolverá 0 por defecto
precio_producto = precios.get(consulta, 0.0)
cantidad_producto = stock.get(consulta, 0)


# 11. Evaluamos con el operador '>' si hay unidades disponibles (devuelve True si es mayor a 0, False si es 0)
hay_stock = cantidad_producto > 0


# 12. Imprimimos el reporte final combinando tuplas, listas, diccionarios y valores booleanos
print("\n=========================================\n         REPORTE DEL PRODUCTO\n=========================================")
print(f"Producto consultado: {consulta}")
print(f"¿Existe en el catálogo?: {existe_en_catalogo}")
print(f"Precio unitario: ${precio_producto}")
print(f"Unidades en bodega: {cantidad_producto}")
print(f"¿Disponible para venta inmediata?: {hay_stock}")
print(f"Categoría asignada (desde tupla): {categorias_oficiales[1]}")