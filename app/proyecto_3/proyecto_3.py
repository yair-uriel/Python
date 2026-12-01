# 1. Mostramos el título del programa usando secuencias de escape para dar estructura visual
print("=========================================\n     ANALIZADOR DE TEXTOS PYTHON 1.0\n=========================================\n")


# 2. Pedimos al usuario que ingrese un texto o párrafo completo y lo guardamos en la variable 'texto'
texto = input("Ingresa el texto o párrafo que deseas analizar:\n> ")


# 3. Usamos la función type() para inspeccionar y confirmar en consola el tipo de dato almacenado
print(f"\n[Verificación técnica] El tipo de dato ingresado es: {type(texto)}")


# 4. Convertimos todo el texto a minúsculas con el método .lower() para hacer búsquedas sin importar mayúsculas
texto_minusculas = texto.lower()


# 5. Solicitamos tres letras al usuario y las convertimos de inmediato a minúsculas con .lower()
print("\nAhora ingresa 3 letras individuales para buscarlas en tu texto:")
letra_1 = input("Primera letra: ").lower()
letra_2 = input("Segunda letra: ").lower()
letra_3 = input("Tercera letra: ").lower()


# 6. Usamos el método .count() sobre el texto en minúsculas para contar cuántas veces aparece cada letra
cantidad_1 = texto_minusculas.count(letra_1)
cantidad_2 = texto_minusculas.count(letra_2)
cantidad_3 = texto_minusculas.count(letra_3)


# 7. Dividimos el texto en una lista de palabras usando .split() (corta por cada espacio) y contamos con len()
lista_palabras = texto.split()
total_palabras = len(lista_palabras)


# 8. Usamos indexación con corchetes [] para obtener el primer carácter (índice 0) y el último (índice -1)
primera_letra = texto[0]
ultima_letra = texto[-1]


# 9. Usamos sub-strings (slicing) con [inicio:fin] para recortar los primeros 15 caracteres como vista previa
vista_previa = texto[0:15]


# 10. Usamos slicing con paso negativo [::-1] para invertir todo el texto carácter por carácter
texto_invertido = texto[::-1]


# 11. Verificamos con el operador 'in' si la palabra "python" existe dentro del texto en minúsculas (devuelve True o False)
contiene_python = "python" in texto_minusculas


# 12. Imprimimos el reporte completo de resultados utilizando f-strings
print("\n=========================================\n         RESULTADOS DEL ANÁLISIS\n=========================================")
print(f"\n1. CONTEO DE LETRAS:")
print(f"   - La letra '{letra_1}' aparece {cantidad_1} veces.")
print(f"   - La letra '{letra_2}' aparece {cantidad_2} veces.")
print(f"   - La letra '{letra_3}' aparece {cantidad_3} veces.")


print(f"\n2. MÉTRICAS DE PALABRAS:")
print(f"   - Cantidad total de palabras: {total_palabras}")


print(f"\n3. INDEXACIÓN Y SUB-STRINGS:")
print(f"   - Letra inicial (índice 0): '{primera_letra}'")
print(f"   - Letra final (índice -1): '{ultima_letra}'")
print(f"   - Vista previa (primeros 15 caracteres): '{vista_previa}...'")
print(f"   - Texto invertido: '{texto_invertido}'")


print(f"\n4. BÚSQUEDA DE PALABRA CLAVE:")
print(f"   - ¿Aparece la palabra 'Python' en el texto?: {contiene_python}")