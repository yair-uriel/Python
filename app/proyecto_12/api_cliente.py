# ==============================================================================
# BLOQUE 1: IMPORTACIONES (Cliente HTTP y Configuración)
# ==============================================================================


# 'requests': Es la librería estándar de facto en Python para realizar peticiones HTTP
# (GET, POST, PUT, DELETE). Nota: Es una librería externa, por lo que requiere
# haber ejecutado 'pip install requests' en el entorno.
import requests


# Importamos la URL base del endpoint y el límite de tiempo de espera desde 'config.py'.
from config import URL_BASE_POKEAPI, TIMEOUT_SEGUNDOS




# ==============================================================================
# BLOQUE 2: TRANSFORMACIÓN Y LIMPIEZA DE DATOS (Data Mapping / DTO)
# ==============================================================================


# Recibe 'data_cruda', que es el diccionario gigante (con cientos de líneas) que
# responde PokéAPI, y devuelve un diccionario pequeño y limpio con solo lo que usamos.
def formatear_datos_pokemon(data_cruda):
    return {
        # Extraemos el número de Pokédex nacional (entero) y el nombre oficial (string)
        "id": data_cruda["id"],
        "nombre": data_cruda["name"],


        # LIST COMPREHENSION SOBRE JSON ANIDADO:
        # En PokéAPI, 'types' es una lista de diccionarios con esta estructura:
        # [{"slot": 1, "type": {"name": "electric", "url": "..."}}]
        # Recorremos cada elemento 't', entramos a la clave "type" y luego a "name",
        # obteniendo una lista limpia de strings. Ejemplo: ["grass", "poison"].
        "tipos": [t["type"]["name"] for t in data_cruda["types"]],


        # CONVERSIÓN DE UNIDADES DE LA API:
        # PokéAPI entrega la altura en decímetros (ej. Pikachu = 4 dm -> 0.4 m)
        # y el peso en hectogramos (ej. Pikachu = 60 hg -> 6.0 kg).
        # Dividimos entre 10 ('/') para obtener metros y kilogramos en punto flotante (float).
        "altura_m": data_cruda["height"] / 10,
        "peso_kg": data_cruda["weight"] / 10,


        # DICT COMPREHENSION (Comprensión de Diccionarios):
        # Transforma una lista de estadísticas complejas en un diccionario clave-valor directo.
        # De: [{"base_stat": 35, "stat": {"name": "hp"}}, ...]
        # A:  {"hp": 35, "attack": 55, "defense": 40, ...}
        "estadisticas": {
            stat["stat"]["name"]: stat["base_stat"] for stat in data_cruda["stats"]
        }
    }




# ==============================================================================
# BLOQUE 3: CONSULTA INDIVIDUAL Y PATRÓN DE RETORNO DUAL (dato, error)
# ==============================================================================


def obtener_pokemon_por_id_o_nombre(identificador):
    # SANITIZACIÓN DE ENTRADA DEL USUARIO:
    # - '.strip()' elimina espacios accidentales al inicio o final (ej. " pikachu " -> "pikachu").
    # - '.lower()' convierte todo a minúsculas (ej. "PIKACHU" -> "pikachu"), ya que
    #   PokéAPI es sensible a mayúsculas y devuelve error 404 si envías "Pikachu".
    #
    # NOTA TÉCNICA: Se asume que 'identificador' entra como string (ej. desde un input()).
    # Si alguien pasara un número entero puro (25 sin comillas), '.strip()' lanzaría AttributeError.
    url = f"{URL_BASE_POKEAPI}/{identificador.strip().lower()}"
    
    try:
        # Realizamos una petición HTTP GET sincrónica.
        # 'timeout=TIMEOUT_SEGUNDOS' evita que el programa quede congelado infinitamente
        # si el servidor remoto no responde.
        respuesta = requests.get(url, timeout=TIMEOUT_SEGUNDOS)
        
        # Evaluamos el código de estado HTTP (Status Code) devuelto por el servidor:
        if respuesta.status_code == 200:
            # 200 OK: El servidor encontró el Pokémon.
            # 'respuesta.json()' parsea el cuerpo de la respuesta HTTP a un diccionario Python,
            # lo pasamos por nuestra función limpiadora y devolvemos una tupla: (datos, None).
            return formatear_datos_pokemon(respuesta.json()), None


        elif respuesta.status_code == 404:
            # 404 Not Found: La conexión funcionó, pero el Pokémon buscado no existe.
            return None, f"No existe ningún Pokémon con el nombre o número '{identificador}'."


        else:
            # Cualquier otro código (500 Internal Server Error, 429 Too Many Requests, 503, etc.).
            return None, f"Error del servidor remoto (Código HTTP: {respuesta.status_code})."
            
    # 'requests.exceptions.RequestException' es la clase padre (base) de TODAS las
    # excepciones de red de la librería requests (ConnectionError, Timeout, TooManyRedirects, etc.).
    # Capturarla atrapa cualquier fallo físico de internet o caída de DNS sin romper el programa.
    except requests.exceptions.RequestException as error:
        # PATRÓN DE RETORNO DUAL (Estilo Go / Rust):
        # Esta función SIEMPRE devuelve una tupla de 2 elementos: (resultado, mensaje_error).
        # - Si todo sale bien: (diccionario_pokemon, None)
        # - Si algo falla     : (None, "Texto explicando qué pasó")
        return None, f"Fallo de conexión con la API: {error}"




# ==============================================================================
# BLOQUE 4: CONSULTA PAGINADA (Query Parameters)
# ==============================================================================


def obtener_listado_paginado(limite, pagina):
    # CÁLCULO MATEMÁTICO DE PAGINACIÓN (Offset-based pagination):
    # - 'limite' (limit): Cuántos Pokémon traer por página (ej. 20).
    # - 'offset'        : Cuántos Pokémon saltar desde el inicio.
    # Ejemplo con limite = 20:
    #   - Página 1: (1 - 1) * 20 = 0  -> Trae del 1 al 20.
    #   - Página 2: (2 - 1) * 20 = 20 -> Salta 20 y trae del 21 al 40.
    #   - Página 3: (3 - 1) * 20 = 40 -> Salta 40 y trae del 41 al 60.
    offset = (pagina - 1) * limite


    # Diccionario con los parámetros de consulta (Query Params).
    parametros = {"limit": limite, "offset": offset}
    
    try:
        # Al pasar 'params=parametros', 'requests' construye y codifica la URL automáticamente:
        # "https://pokeapi.co/api/v2/pokemon?limit=20&offset=0"
        # Es mucho más seguro y limpio que concatenar strings manualmente con '?' y '&'.
        respuesta = requests.get(URL_BASE_POKEAPI, params=parametros, timeout=TIMEOUT_SEGUNDOS)
        
        if respuesta.status_code == 200:
            data = respuesta.json()
            # Devolvemos un diccionario estructurado con metadatos útiles para la paginación:
            # - "total"     : Cantidad total de Pokémon en toda la API (para calcular total de páginas).
            # - "offset"    : Desde qué índice empezamos (útil para numerar la lista en pantalla).
            # - "resultados": Lista de diccionarios pequeños [{"name": "bulbasaur", "url": "..."}, ...].
            return {
                "total": data["count"],
                "offset": offset,
                "resultados": data["results"]
            }, None


        return None, f"No se pudo recuperar el catálogo (Código HTTP: {respuesta.status_code})."
        
    except requests.exceptions.RequestException as error:
        return None, f"Fallo de conexión con la API: {error}"