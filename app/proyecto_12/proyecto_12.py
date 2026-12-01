# ==============================================================================
# INSTRUCCIONES DE INSTALACIÓN DE DEPENDENCIAS (Entorno Virtual / Terminal)
# ==============================================================================
# 'requests' es la única librería de terceros en este proyecto.
# DUDA COMÚN: "¿Por qué a veces falla 'pip install requests' y funciona
# 'python -m pip install requests'?"
# RESPUESTA: Si tienes varias versiones de Python instaladas en tu computadora,
# 'pip' a secas puede instalar la librería en una versión distinta a la que usa
# tu editor. Ejecutar 'python -m pip' garantiza que el paquete se instale
# exactamente dentro del intérprete Python activo.
# pip install requests
# python -m pip install requests




# ==============================================================================
# BLOQUE 1: IMPORTACIONES MODULARES (Arquitectura en Capas)
# ==============================================================================


# Importamos únicamente los elementos estrictamente necesarios de cada módulo local.
# Esto mantiene el espacio de nombres (namespace) limpio y deja explícito de dónde
# proviene cada función.
from config import RUTA_ARCHIVO_JSON
from almacenamiento import cargar_pokedex_local, guardar_pokemon_en_json
from api_cliente import obtener_pokemon_por_id_o_nombre, obtener_listado_paginado




# ==============================================================================
# BLOQUE 2: CAPA DE PRESENTACIÓN (Formateo Visual en Consola)
# ==============================================================================


def mostrar_ficha_pokemon(pokemon):
    print("\n=================================================")
    
    # FORMATEO NUMÉRICO CON CEROS A LA IZQUIERDA (:03d):
    # - 'd' indica número entero decimal.
    # - '03' rellena con ceros a la izquierda hasta completar 3 dígitos.
    #   Ejemplo: 4 -> "004", 25 -> "025", 448 -> "448".
    # - '.upper()' transforma el nombre a MAYÚSCULAS ("lucario" -> "LUCARIO").
    print(f"   #{pokemon['id']:03d} - {pokemon['nombre'].upper()}")
    print("=================================================")
    
    # UNIÓN DE LISTAS A TEXTO (', '.join):
    # 'pokemon["tipos"]' es una lista, ej. ["fighting", "steel"].
    # ', '.join(...) la une en un solo string separado por coma y espacio: "fighting, steel".
    # '.title()' pone en mayúscula la primera letra de cada palabra: "Fighting, Steel".
    print(f"   Tipos:  {', '.join(pokemon['tipos']).title()}")
    print(f"   Altura: {pokemon['altura_m']} m | Peso: {pokemon['peso_kg']} kg")
    print("   Estadísticas Base:")
    
    # ITERACIÓN SOBRE DICCIONARIOS (.items()):
    # 'pokemon["estadisticas"]' es un dict: {"hp": 70, "attack": 110, ...}.
    # '.items()' nos entrega en cada vuelta tanto la clave ('stat') como su valor ('valor').
    # ':<16' alinea el nombre de la estadística a la izquierda reservando 16 caracteres
    # para que los dos puntos ':' queden perfectamente alineados en columna.
    for stat, valor in pokemon["estadisticas"].items():
        print(f"     - {stat:<16}: {valor}")
    print("=================================================")




# ==============================================================================
# BLOQUE 3: CASO DE USO 1 - CONSULTA REMOTA Y PERSISTENCIA LOCAL
# ==============================================================================


def flujo_buscar_pokemon():
    # '.strip()' limpia espacios accidentales antes y después del texto ingresado.
    identificador = input("\nIngresa el NOMBRE o NÚMERO del Pokémon (ej. lucario o 448): ").strip()
    
    # GUARD CLAUSE (Cláusula de Guarda / Retorno Temprano):
    # En Python, un string vacío "" se evalúa como False en un contexto booleano.
    # Si 'not identificador' es True, cortamos la ejecución inmediatamente con 'return'
    # para evitar hacer una petición inútil a internet y evitar anidar todo el código
    # dentro de un 'else' gigante.
    if not identificador:
        print("⚠️ El campo no puede estar vacío.")
        return


    print("🌐 Consultando PokéAPI...")
    
    # DESEMPAQUETADO DE TUPLA (Tuple Unpacking):
    # Recibimos los dos valores que devuelve 'api_cliente.py': (resultado, error).
    pokemon, error = obtener_pokemon_por_id_o_nombre(identificador)


    # Primero verificamos si hubo algún problema (red, 404, timeout).
    if error:
        print(f"❌ {error}")
    else:
        # Si 'error' es None, tenemos garantía de que 'pokemon' contiene un diccionario válido.
        mostrar_ficha_pokemon(pokemon)
        
        # Conectamos la salida de la capa de API con la entrada de la capa de Almacenamiento.
        # 'guardar_pokemon_en_json' devuelve True si era nuevo, o False si ya estaba en el archivo.
        fue_guardado = guardar_pokemon_en_json(pokemon)
        if fue_guardado:
            print(f"💾 '{pokemon['nombre'].capitalize()}' guardado en '{RUTA_ARCHIVO_JSON}'.")
        else:
            print(f"ℹ️ '{pokemon['nombre'].capitalize()}' ya existía en '{RUTA_ARCHIVO_JSON}'.")




# ==============================================================================
# BLOQUE 4: CASO DE USO 2 - CATÁLOGO PAGINADO CON VALIDACIÓN NUMÉRICA
# ==============================================================================


def flujo_listar_todos():
    # Validamos que ambas entradas puedan convertirse a enteros y sean estrictamente positivas (> 0).
    # Pedir página 0 o límite negativo no tiene sentido lógico en paginación.
    try:
        limite = int(input("\n¿Cuántos Pokémon deseas ver por página? (ej. 15): "))
        pagina = int(input("¿Qué número de página deseas consultar? (ej. 1): "))
        if limite <= 0 or pagina <= 0:
            raise ValueError("Los valores deben ser mayores a cero.")
    except ValueError:
        print("⚠️ Entrada inválida: Ingresa números enteros positivos.")
        return


    print("🌐 Descargando listado...")
    datos_pagina, error = obtener_listado_paginado(limite, pagina)


    if error:
        print(f"❌ {error}")
    else:
        # Calculamos el número real del primer Pokémon de esta página para la numeración visual.
        # Si estamos en página 2 con límite 15, 'offset' es 15, así que el primero es el #16.
        inicio = datos_pagina["offset"] + 1
        print(f"\n📋 Catálogo General (Total en API: {datos_pagina['total']} | Página {pagina}):")
        print("-" * 45)
        
        # ENUMERATE CON INICIO PERSONALIZADO (start=inicio):
        # 'enumerate()' recorre la lista entregando (contador, elemento).
        # Al pasar 'start=inicio', evitamos que la numeración siempre empiece en 0 o 1
        # y hacemos que continúe exactamente desde el número correspondiente a la página.
        # ':04d' formatea el índice a 4 dígitos (ej. #0016) porque hoy existen más de 1,000 Pokémon.
        for indice, item in enumerate(datos_pagina["resultados"], start=inicio):
            print(f"   #{indice:04d} -> {item['name'].capitalize()}")
        print("-" * 45)




# ==============================================================================
# BLOQUE 5: CASO DE USO 3 - CONSULTA Y ORDENAMIENTO DE DATOS LOCALES
# ==============================================================================


def flujo_ver_guardados():
    # Leemos la lista de diccionarios desde el archivo JSON local.
    historial = cargar_pokedex_local()
    
    # Si la lista está vacía '[]', informamos al usuario y salimos con retorno temprano.
    if not historial:
        print(f"\n📭 Aún no hay Pokémon guardados en '{RUTA_ARCHIVO_JSON}'.")
        return


    print(f"\n📂 POKÉMON ALMACENADOS LOCALMENTE ({len(historial)}):")
    print("-" * 52)
    
    # ORDENAMIENTO CON FUNCIÓN ANÓNIMA (sorted + lambda):
    # Como los Pokémon se fueron guardando en el JSON según el orden en que los buscaste
    # (ej. primero #448 Lucario y luego #001 Bulbasaur), 'sorted()' crea una copia ordenada
    # de la lista sin alterar el archivo original.
    # - key=lambda x: x["id"] : Le dice a Python: "Para comparar cada diccionario 'x',
    #   fíjate únicamente en el valor numérico de su clave 'id'".
    for p in sorted(historial, key=lambda x: x["id"]):
        tipos = " / ".join(p["tipos"]).title()
        print(f"   #{p['id']:03d} {p['nombre'].capitalize():<15} | Tipos: {tipos}")
    print("-" * 52)




# ==============================================================================
# BLOQUE 6: BUCLE PRINCIPAL DE INTERFAZ Y ENRUTAMIENTO (Controlador)
# ==============================================================================


def iniciar_aplicacion():
    while True:
        print("\n=================================================")
        print("      POKÉDEX MODULAR - CLIENTE REST API")
        print("=================================================")
        print("[1] Buscar Pokémon por nombre o número (y guardar)")
        print("[2] Mostrar catálogo general (paginado)")
        print("[3] Ver Pokémon guardados en JSON local")
        print("[4] Salir")


        # Capturamos la opción como string (sin convertir a int).
        # VENTAJA TÉCNICA: No necesitamos bloque 'try-except' aquí porque cualquier texto
        # inesperado (como "hola" o Enter vacío) simplemente caerá en el 'case _:' de abajo.
        opcion = input("\nSelecciona una opción (1-4): ").strip()


        match opcion:
            case "1":
                flujo_buscar_pokemon()
            case "2":
                flujo_listar_todos()
            case "3":
                flujo_ver_guardados()
            case "4":
                print("👋 Cerrando aplicación. ¡Tus datos quedaron guardados en JSON!")
                break
            # 'case _:' es el comodín (wildcard) de match-case. Equivale al 'else:' final
            # y captura cualquier valor que no haya coincidido con "1", "2", "3" o "4".
            case _:
                print("⚠️ Opción no válida. Elige un número entre 1 y 4.")




# ==============================================================================
# BLOQUE 7: PUNTO DE ENTRADA DE EJECUCIÓN
# ==============================================================================


if __name__ == "__main__":
    iniciar_aplicacion()