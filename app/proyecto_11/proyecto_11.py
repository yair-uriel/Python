# ==============================================================================
# BLOQUE 1: IMPORTACIÓN DE LA BIBLIOTECA ESTÁNDAR
# ==============================================================================


# 'os': Permite interactuar con el sistema operativo (rutas, recorridos de carpetas).
import os


# 're': Módulo de Expresiones Regulares (Regular Expressions) para buscar patrones complejos
# en cadenas de texto (como correos, cédulas, placas o números de serie).
import re


# 'shutil' (Shell Utilities): Operaciones de alto nivel sobre archivos y carpetas
# (copiar, mover, borrar árboles completos y comprimir/descomprimir archivos .zip/.tar).
import shutil


# 'time': Funciones relacionadas con el reloj del sistema, ideal para medir tiempos de ejecución.
import time


# 'math': Funciones matemáticas (redondeos hacia arriba/abajo, trigonometría, etc.).
import math


# 'date' (desde 'datetime'): Clase especializada únicamente en manejar fechas (Año-Mes-Día)
# sin incluir horas ni minutos.
from datetime import date


# 'Path' (desde 'pathlib'): El enfoque moderno y orientado a objetos para manejar rutas
# de archivos sin preocuparnos si estamos en Windows ('\') o Linux/Mac ('/').
from pathlib import Path


# 'namedtuple' y 'Counter' (desde 'collections'): Estructuras de datos especializadas de alto rendimiento.
# - namedtuple: Crea tuplas con nombres en sus campos (como una clase ligera e inmutable).
# - Counter: Un diccionario especializado para contar frecuencias automáticamente.
from collections import namedtuple, Counter




# ==============================================================================
# BLOQUE 2: DEFINICIÓN DE ESTRUCTURA DE DATOS
# ==============================================================================


# Creamos una fábrica de objetos llamada 'Hallazgo' con dos atributos: 'archivo' y 'numero_serie'.
#
# DUDA COMÚN: "¿Por qué usar 'namedtuple' en vez de un diccionario {'archivo': ..., 'serie': ...}
# o una tupla normal ('a.txt', 'NRTX-123')?"
# RESPUESTA:
# 1. Frente a una tupla normal: Evita tener que recordar índices mágicos como item[0] o item[1].
#    Permite escribir 'item.archivo', haciendo el código mucho más legible.
# 2. Frente a un diccionario: Ocupa mucha menos memoria RAM y es inmutable (no se puede
#    alterar por accidente durante la generación del reporte).
Hallazgo = namedtuple("Hallazgo", ["archivo", "numero_serie"])




# ==============================================================================
# BLOQUE 3: PREPARACIÓN DEL ENTORNO DE PRUEBA (Simulación)
# ==============================================================================


def preparar_paquete_auditoria():
    # Creamos un objeto Path apuntando a una carpeta temporal. (Aún no existe en el disco).
    carpeta_origen = Path("Datos_Crudos_Temp")


    # El operador '/' en objetos 'Path' está sobrecargado: une rutas de forma segura.
    # '.mkdir()': Crea el directorio en el disco duro.
    # - parents=True: Si 'Datos_Crudos_Temp' o 'Subcarpeta_A' no existen, crea toda la ruta completa.
    # - exist_ok=True: Si la carpeta ya existía de una ejecución anterior, NO lanza error (FileExistsError).
    (carpeta_origen / "Subcarpeta_A" / "Nivel_2").mkdir(parents=True, exist_ok=True)
    (carpeta_origen / "Subcarpeta_B").mkdir(parents=True, exist_ok=True)


    # '.write_text()': Atajo moderno de pathlib que abre el archivo, escribe el texto,
    # aplica la codificación UTF-8 (para tildes y eñes) y cierra el archivo en una sola línea.
    (carpeta_origen / "Subcarpeta_A" / "reporte_enero.txt").write_text(
        "Inventario general sin novedades técnicas.", encoding="utf-8"
    )
    (carpeta_origen / "Subcarpeta_A" / "Nivel_2" / "servidor_principal.txt").write_text(
        "Equipo activo identificado con serial NRTX-84920 en nodo central.", encoding="utf-8"
    )
    (carpeta_origen / "Subcarpeta_B" / "respaldo_red.txt").write_text(
        "Switch secundario registrado bajo código NRTX-10492 y verificado.", encoding="utf-8"
    )
    (carpeta_origen / "Subcarpeta_B" / "licencia_caducada.txt").write_text(
        "Registro antiguo asociado al serial NKLM-99301 fuera de servicio.", encoding="utf-8"
    )


    # 'shutil.make_archive(nombre_base, formato, carpeta_raiz)':
    # Toma todo lo que hay dentro de 'carpeta_origen' y crea 'Paquete_Auditoria.zip'.
    # Nota: No debes poner '.zip' en el primer argumento porque shutil lo añade automáticamente.
    shutil.make_archive("Paquete_Auditoria", "zip", carpeta_origen)
    
    # 'shutil.rmtree()': Borra una carpeta y TODO su contenido (subcarpetas y archivos) de forma
    # permanente (no pasa por la Papelera de Reciclaje).
    # DUDA COMÚN: "¿Por qué no usar os.rmdir()?"
    # RESPUESTA: 'os.rmdir()' falla si la carpeta no está completamente vacía.
    shutil.rmtree(carpeta_origen)




# ==============================================================================
# BLOQUE 4: MOTOR DE BÚSQUEDA FORENSE
# ==============================================================================


def ejecutar_buscador():
    # Generamos el escenario de prueba antes de iniciar la medición
    preparar_paquete_auditoria()


    # 'time.time()' devuelve un número decimal (float) con los segundos transcurridos desde
    # el "Epoch" (1 de enero de 1970 a las 00:00:00 UTC). Nos sirve como cronómetro de inicio.
    inicio_tiempo = time.time()


    archivo_zip = "Paquete_Auditoria.zip"
    carpeta_destino = "Auditoria_Extraida"


    # Extrae el contenido del archivo .zip dentro de la carpeta 'Auditoria_Extraida'.
    # Si 'carpeta_destino' no existe, shutil la crea automáticamente.
    shutil.unpack_archive(archivo_zip, carpeta_destino, "zip")


    # --------------------------------------------------------------------------
    # ANATOMÍA DE LA EXPRESIÓN REGULAR: r"N[A-Z]{3}-\d{5}"
    # --------------------------------------------------------------------------
    # - r"..." (Raw String): Indica a Python que no interprete la barra invertida '\' como
    #   carácter de escape (como '\n'), sino que se la pase intacta al motor de Regex.
    # - N       : Debe empezar literalmente con la letra 'N' mayúscula.
    # - [A-Z]{3}: Seguida exactamente de 3 letras mayúsculas entre la A y la Z.
    # - -       : Seguida literalmente de un guion medio.
    # - \d{5}   : Seguida exactamente de 5 dígitos numéricos (del 0 al 9).
    #
    # 're.compile()' pre-compila el patrón en memoria. Es una buena práctica de rendimiento
    # cuando vas a usar el mismo patrón cientos o miles de veces dentro de un bucle.
    patron_serie = re.compile(r"N[A-Z]{3}-\d{5}")


    resultados_encontrados = []
    # Inicializamos un contador vacío. Si intentamos sumar a una clave que aún no existe
    # (ej. conteo_prefijos['NRTX'] += 1), Counter asume que empezaba en 0 y no lanza KeyError.
    conteo_prefijos = Counter()


    # --------------------------------------------------------------------------
    # RECORRIDO RECURSIVO CON os.walk()
    # --------------------------------------------------------------------------
    # 'os.walk()' actúa como un explorador que baja nivel por nivel por todas las carpetas.
    # En cada paso (iteración), entrega una tupla de 3 elementos:
    # 1. ruta_actual : Ruta de la carpeta que está mirando en ese instante.
    # 2. subcarpetas : Lista con los nombres de las carpetas hijas dentro de 'ruta_actual'.
    # 3. archivos    : Lista con los nombres de los archivos dentro de 'ruta_actual'.
    for ruta_actual, subcarpetas, archivos in os.walk(carpeta_destino):
        # Iteramos sobre cada archivo encontrado en la carpeta actual
        for nombre_archivo in archivos:
            # Filtro de seguridad: ignoramos imágenes, ejecutables o archivos ocultos del sistema
            if nombre_archivo.endswith(".txt"):
                # Une la carpeta y el archivo con el separador correcto del sistema operativo
                # Ejemplo: "Auditoria_Extraida/Subcarpeta_B/respaldo_red.txt"
                ruta_completa = os.path.join(ruta_actual, nombre_archivo)
                
                # 'with open(...) as archivo:' es un Context Manager. Garantiza que el archivo
                # se cierre automáticamente al terminar el bloque, incluso si ocurre un error al leerlo.
                with open(ruta_completa, mode="r", encoding="utf-8") as archivo:
                    # Leemos todo el texto del archivo en memoria
                    contenido = archivo.read()
                    
                    # 'patron_serie.search(contenido)' escanea todo el texto buscando la PRIMERA
                    # aparición del patrón.
                    # - Si lo encuentra, devuelve un objeto 'Match'.
                    # - Si NO lo encuentra, devuelve 'None'.
                    # (Nota: Si un archivo pudiera tener varios seriales, usaríamos '.findall()').
                    coincidencia = patron_serie.search(contenido)
                    
                    # Evaluamos si 'coincidencia' es distinto de None (es decir, hubo hallazgo)
                    if coincidencia:
                        # '.group()' extrae el texto exacto que cumplió la regla (ej. "NRTX-84920")
                        serie_detectada = coincidencia.group()
                        
                        # Instanciamos nuestra namedtuple y la agregamos a la lista de resultados
                        resultados_encontrados.append(Hallazgo(nombre_archivo, serie_detectada))
                        
                        # Slicing de strings: 'serie_detectada[:4]' toma desde el índice 0 hasta el 3
                        # (4 caracteres en total, ej. "NRTX") y suma 1 en el Counter.
                        conteo_prefijos[serie_detectada[:4]] += 1


    # Detenemos el cronómetro
    fin_tiempo = time.time()
    
    # Restamos fin menos inicio para obtener los segundos exactos (ej. 0.0042 segundos).
    # 'math.ceil()' redondea SIEMPRE hacia el entero superior (0.0042 -> 1), tal como suelen
    # exigir este tipo de auditorías de tiempo mínimo.
    duracion_segundos = math.ceil(fin_tiempo - inicio_tiempo)


    # 'date.today()' obtiene la fecha actual del sistema y '.strftime()' (String Format Time)
    # la transforma en texto legible: %d (día a 2 dígitos), %m (mes), %Y (año a 4 dígitos).
    fecha_hoy = date.today().strftime("%d/%m/%Y")




    # ==========================================================================
    # BLOQUE 5: FORMATEO DE REPORTE TABULAR EN CONSOLA
    # ==========================================================================


    # Multiplicación de strings: '"-" * 54' dibuja una línea horizontal de 54 guiones.
    print("-" * 54)
    print(f"Fecha de búsqueda: {fecha_hoy}\n")
    
    # ALINEACIÓN EN F-STRINGS:
    # {'ARCHIVO':<28} significa: "Imprime la palabra ARCHIVO y rellena con espacios a la derecha
    # (alineado a la izquierda '<') hasta completar exactamente 28 caracteres de ancho".
    # Esto garantiza que la segunda columna ('NRO. SERIE') quede perfectamente alineada en vertical.
    print(f"{'ARCHIVO':<28} {'NRO. SERIE'}")
    print(f"{'-'*7:<28} {'-'*10}")
    
    for item in resultados_encontrados:
        # Gracias a 'namedtuple', accedemos a los datos con claridad total (item.archivo)
        print(f"{item.archivo:<28} {item.numero_serie}")
        
    print(f"\nNúmeros encontrados: {len(resultados_encontrados)}")
    
    # Convertimos 'conteo_prefijos' a 'dict()' estándar solo para que se imprima limpio
    # como {'NRTX': 2, 'NKLM': 1} en lugar de Counter({'NRTX': 2, 'NKLM': 1}).
    print(f"Frecuencia por prefijo (Counter): {dict(conteo_prefijos)}")
    print(f"Duración de la búsqueda: {duracion_segundos} segundo(s)")
    print("-" * 54)




# ==============================================================================
# BLOQUE 6: PUNTO DE ENTRADA
# ==============================================================================


if __name__ == "__main__":
    ejecutar_buscador()