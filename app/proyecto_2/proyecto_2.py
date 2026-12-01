# 1. Mostramos un encabezado claro para presentar la herramienta
print("=========================================\n   CALCULADORA DE COMISIONES (13%)\n=========================================\n")


# 2. Solicitamos el nombre del vendedor; este dato se queda como texto (str)
nombre_vendedor = input("Por favor, ingresa tu nombre: ")


# 3. Solicitamos el monto de ventas; input() lo captura inicialmente como texto (str)
ventas_texto = input("Ingresa el total de tus ventas este mes ($): ")


# 4. Convertimos (casting) el texto a número decimal (float) para poder hacer cálculos matemáticos
ventas_numero = float(ventas_texto)


# 5. Definimos el porcentaje de comisión en una variable para que el código sea fácil de leer y modificar
porcentaje_comision = 13


# 6. Calculamos la comisión usando operadores aritméticos (* para multiplicar, / para dividir)
comision_exacta = ventas_numero * porcentaje_comision / 100


# 7. Redondeamos el resultado a un máximo de 2 decimales usando la función round(numero, decimales)
comision_final = round(comision_exacta, 2)


# 8. Imprimimos el reporte final usando un f-string (f"...") que permite insertar variables dentro de llaves {}
print(f"\nHola {nombre_vendedor}, tus comisiones de este mes son de: ${comision_final}")