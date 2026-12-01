# ==============================================================================
# BLOQUE 1: DEFINICIÓN DE GENERADORES (Control de estado y evaluación perezosa)
# ==============================================================================


# 'def' define una función, pero como contiene la palabra clave 'yield' en su interior,
# Python NO la trata como una función normal, sino como una "función generadora".
def generar_perfumeria():
    # Inicializamos una variable local entera en 1.
    # DUDA COMÚN: "¿Esta variable se reinicia cada vez que pido un turno?"
    # RESPUESTA: No. Esta línea solo se ejecuta la PRIMERA vez que se avanza el generador.
    # Después, Python congela el entorno local en memoria (el frame de ejecución)
    # y recuerda exactamente qué valor tenía 'numero'.
    numero = 1


    # Iniciamos un bucle infinito controlado.
    # DUDA COMÚN: "¿Un 'while True' no va a colgar o congelar mi computadora?"
    # RESPUESTA: No, porque dentro del bucle existe un 'yield'. El 'yield' actúa como un
    # freno de mano: detiene la ejecución y devuelve el control al programa principal
    # hasta que alguien vuelva a pedir explícitamente el siguiente dato.
    while True:
        # 'yield' hace dos cosas simultáneamente:
        # 1. Entrega (retorna) el string formateado (f-string) hacia afuera. Ejemplo: "P-1".
        # 2. Pausa la función en esta línea exacta y guarda todas sus variables locales en RAM.
        yield f"P-{numero}"


        # Esta línea NO se ejecuta inmediatamente después del yield.
        # Se ejecutará únicamente cuando se vuelva a invocar 'next()' sobre este generador.
        # Incrementa el contador en 1 (equivale a: numero = numero + 1) antes de volver
        # a evaluar el 'while True' y chocar de nuevo con el 'yield'.
        numero += 1




# Repetimos la misma lógica exacta para el área de Farmacia.
# Al estar en una función separada, su variable 'numero' vive en un ámbito (scope)
# totalmente aislado del generador de perfumería.
def generar_farmacia():
    numero = 1
    while True:
        yield f"F-{numero}"
        numero += 1




# Repetimos la misma lógica para Cosmética.
# NOTA DE INGENIERÍA: En un entorno de producción, podríamos haber creado una sola
# función 'generar_turno(prefijo)' y pasarle "P", "F" o "C" como argumento para
# evitar repetir código (principio DRY: Don't Repeat Yourself).
def generar_cosmetica():
    numero = 1
    while True:
        yield f"C-{numero}"
        numero += 1




# ==============================================================================
# BLOQUE 2: INSTANCIACIÓN EN MEMORIA
# ==============================================================================


# DUDA COMÚN: "¿Aquí ya se ejecutó el 'while True' y se generó el 'P-1'?"
# RESPUESTA: No. Al llamar a una función generadora con paréntesis '()', Python NO
# ejecuta ni una sola línea de su código interno. Lo que hace es crear un
# "objeto generador" (un iterador) en la memoria RAM y asignarlo a la variable.
turno_perfumeria = generar_perfumeria()
turno_farmacia = generar_farmacia()
turno_cosmetica = generar_cosmetica()




# ==============================================================================
# BLOQUE 3: DEFINICIÓN DEL DECORADOR (Funciones de Orden Superior)
# ==============================================================================


# En Python, las funciones son "ciudadanos de primera clase": pueden pasarse como
# argumentos a otras funciones, guardarse en variables o retornarse como resultado.
# 'decorar_ticket' es una función que recibe OTRA función ('funcion_entrega') como parámetro.
def decorar_ticket(funcion_entrega):


    # Definimos una función interna (anidada) llamada 'envoltura' (wrapper).
    # Esta función será la que realmente se ejecute cuando llamemos a 'imprimir_ticket'.
    # Recibe 'generador_area' porque la función original que vamos a envolver necesita ese dato.
    def envoltura(generador_area):
        # 1. Lógica previa: Se ejecuta ANTES de la función original.
        # '\n' es un carácter de escape que inserta un salto de línea (un Enter).
        print("\n*********************************")
        print("         SU TURNO ES:")


        # 2. Ejecución de la función original: Aquí llamamos a la función que recibimos
        # por parámetro ('funcion_entrega'), pasándole el generador que recibió 'envoltura'.
        funcion_entrega(generador_area)


        # 3. Lógica posterior: Se ejecuta DESPUÉS de que la función original termine su trabajo.
        print("   Aguarde y será atendido")
        print("*********************************\n")


    # Devolvemos la función 'envoltura' SIN paréntesis.
    # DUDA COMÚN: "¿Por qué no lleva paréntesis 'return envoltura()'?"
    # RESPUESTA: Porque no queremos ejecutarla en este momento, queremos devolver el objeto
    # función listo para ser usado más adelante cuando el usuario pida un ticket.
    return envoltura




# ==============================================================================
# BLOQUE 4: APLICACIÓN DEL DECORADOR Y CONSUMO DEL GENERADOR
# ==============================================================================


# El símbolo '@' es "azúcar sintáctico" (syntactic sugar).
# Escribir '@decorar_ticket' justo encima de 'def imprimir_ticket...' es exactamente
# equivalente a escribir esta línea después de definir la función:
# imprimir_ticket = decorar_ticket(imprimir_ticket)
# Es decir, sobrescribe el nombre 'imprimir_ticket' con la función 'envoltura'.
@decorar_ticket
def imprimir_ticket(generador_area):
    # 'next()' es una función integrada (built-in) de Python que toma un iterador/generador
    # y fuerza su ejecución hasta encontrar el próximo 'yield'.
    # Cuando lo encuentra, extrae el valor ("P-1", "F-1", etc.), lo imprime con espacios
    # para centrarlo visualmente y vuelve a congelar el generador.
    print(f"            {next(generador_area)}")

proyecto_10.py

# ==============================================================================
# BLOQUE 1: IMPORTACIÓN MODULAR (Separación de responsabilidades)
# ==============================================================================


# 'from ... import ...' busca el archivo 'turnero_farmacia.py' (o el paquete con ese nombre)
# en el mismo directorio y extrae únicamente los objetos que necesitamos en memoria.
#
# DUDA COMÚN: "¿Si importo 'turno_perfumeria', se reinicia su contador cada vez que lo uso aquí?"
# RESPUESTA: No. Al ejecutar esta línea 'from ... import', Python lee 'turnero_farmacia.py'
# UNA SOLA VEZ, crea los tres generadores en memoria RAM y aquí simplemente estamos
# trayendo una referencia (un acceso directo) a esos mismos objetos vivos.
from turnero_farmacia import (
    turno_perfumeria,
    turno_farmacia,
    turno_cosmetica,
    imprimir_ticket
)




# ==============================================================================
# BLOQUE 2: CAPTURA Y VALIDACIÓN DE ENTRADAS (Programación Defensiva)
# ==============================================================================


def pedir_area():
    # Creamos un bucle infinito para atrapar al usuario hasta que ingrese un dato válido.
    # La única forma de escapar de este 'while True' es llegando al 'return opcion'.
    while True:
        # Interfaz visual en consola (CLI)
        print("=========================================")
        print("   DISPENSADOR DE TURNOS - FARMACIA")
        print("=========================================")
        print("[1] Perfumería")
        print("[2] Farmacia")
        print("[3] Cosmética")
        print("[4] Salir del sistema")


        # ----------------------------------------------------------------------
        # ESTRUCTURA COMPLETA DE MANEJO DE EXCEPCIONES (try - except - else - finally)
        # ----------------------------------------------------------------------
        
        # 'try': Aquí colocamos el código "peligroso" que puede fallar porque depende
        # de un factor externo impredecible (lo que escriba el humano en el teclado).
        try:
            # 1. 'input()' detiene el programa, espera a que el usuario escriba y presione Enter.
            #    IMPORTANTE: 'input()' SIEMPRE devuelve un texto (str), incluso si escribes "1".
            # 2. 'int()' intenta convertir ese texto a un número entero.
            #    Si el usuario escribe "abc" o deja vacío y da Enter, 'int()' falla
            #    inmediatamente y lanza una excepción interna llamada 'ValueError'.
            opcion = int(input("\nSeleccione el área deseada (1-4): "))
            
            # Si 'int()' tuvo éxito, ahora validamos la regla de negocio (rango permitido).
            # Usamos una tupla '(1, 2, 3, 4)' en lugar de una lista '[1, 2, 3, 4]' porque
            # las tuplas son inmutables y ocupan menos memoria para validaciones rápidas.
            if opcion not in (1, 2, 3, 4):
                # 'raise' permite disparar un error de forma intencional y manual.
                # DUDA COMÚN: "¿Para qué provocar un error a propósito?"
                # RESPUESTA: Para unificar la salida. Si el usuario escribe "99" (un entero válido,
                # pero opción inválida), forzamos un 'ValueError' para que salte exactamente
                # al mismo bloque 'except' que atrapa las letras, evitando duplicar mensajes de error.
                raise ValueError("Número fuera de rango")
                
        # 'except ValueError': Es la red de seguridad. Si dentro del 'try' ocurrió un ValueError
        # (ya sea porque 'int()' falló con letras o porque nosotros ejecutamos 'raise'),
        # Python salta aquí sin cerrar el programa abruptamente (sin "crashear").
        except ValueError:
            print("\n⚠️ Error de entrada: Por favor, ingrese únicamente un número válido entre 1 y 4.\n")
            
        # 'else': Este bloque es opcional en Python y muchos programadores lo olvidan.
        # Se ejecuta ÚNICA Y EXCLUSIVAMENTE si el bloque 'try' terminó limpio, sin errores.
        else:
            # Al ejecutar 'return opcion', rompemos el bucle 'while True' y devolvemos
            # el número entero limpio (1, 2, 3 o 4) a quien haya llamado a 'pedir_area()'.
            return opcion
            
        # 'finally': Este bloque se ejecuta SIEMPRE, ocurra un error o no, e INCLUSO
        # antes de que el 'return' del 'else' abandone la función.
        finally:
            # 'pass' es una instrucción nula (no hace nada). Se usa cuando la sintaxis
            # exige escribir algo en el bloque, pero aún no tenemos lógica que ejecutar allí
            # (por ejemplo, cerrar una base de datos o guardar un log de auditoría).
            pass




# ==============================================================================
# BLOQUE 3: ORQUESTACIÓN PRINCIPAL Y ENRUTAMIENTO (match-case)
# ==============================================================================


def iniciar_dispensador():
    # Este bucle mantiene el kiosco o pantalla táctil encendida para atender
    # a infinitos clientes uno detrás de otro.
    while True:
        # Llamamos a 'pedir_area()'. El programa se pausa ahí hasta que el usuario
        # elija una opción válida. Cuando la elige, el resultado se guarda en 'seleccion'.
        seleccion = pedir_area()


        # 'match - case' (Structural Pattern Matching, disponible desde Python 3.10).
        # Es la alternativa moderna, limpia y más legible a encadenar múltiples 'if / elif / else'.
        # Evalúa el valor de 'seleccion' y salta directamente al caso que coincida.
        match seleccion:
            case 1:
                # Pasamos el objeto generador 'turno_perfumeria' (sin paréntesis)
                # a la función decorada 'imprimir_ticket'.
                imprimir_ticket(turno_perfumeria)
            case 2:
                imprimir_ticket(turno_farmacia)
            case 3:
                imprimir_ticket(turno_cosmetica)
            case 4:
                print("\n👋 Cerrando dispensador de turnos. ¡Gracias por su visita!")
                # 'break' rompe el bucle 'while True' de 'iniciar_dispensador()'.
                # Al no quedar más código debajo, el programa finaliza ordenadamente.
                break




# ==============================================================================
# BLOQUE 4: PUNTO DE ENTRADA SEGURO (Entry Point)
# ==============================================================================


# DUDA COMÚN: "¿Qué significa esta línea tan rara con guiones bajos y para qué sirve?"
# RESPUESTA: '__name__' es una variable especial automática que Python crea en cada archivo.
# - Si ejecutas ESTE archivo directamente (ej: 'python main.py'), Python asigna a '__name__'
#   el valor exacto de "__main__". La condición es Verdadera y arranca el programa.
# - Si otro archivo en el futuro hace 'import main' para reutilizar la función 'pedir_area()',
#   Python asigna a '__name__' el valor "main". La condición será Falsa y evitará que
#   el dispensador arranque solo al ser importado.
if __name__ == "__main__":
    iniciar_dispensador()