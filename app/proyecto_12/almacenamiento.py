"""Módulo de persistencia local en formato JSON para la Pokédex.


Provee funciones para leer y almacenar el historial de Pokémon consultados
en el archivo configurado en RUTA_ARCHIVO_JSON, manteniendo la codificación
UTF-8 y evitando duplicados mediante verificación por identificador (id).
"""


# 1. Importamos el módulo nativo 'json' y nuestras constantes desde 'config.py'
import json
from config import RUTA_ARCHIVO_JSON




# 2. Función para leer el historial local; devuelve una lista de diccionarios
def cargar_pokedex_local():
    """Carga el historial de Pokémon guardado en el archivo JSON local.


    Comprueba previamente si el archivo existe en el disco duro para evitar
    errores de lectura en la primera ejecución del sistema.


    Returns:
        list[dict]: Lista de diccionarios con los registros de Pokémon
            almacenados previamente. Devuelve una lista vacía [] si el
            archivo aún no existe.


    Raises:
        json.JSONDecodeError: Si el archivo existe pero su contenido está
            corrupto, vacío o no tiene una estructura JSON válida.
        PermissionError: Si no se tienen permisos de lectura sobre el archivo.
    """
    # Verificamos si el archivo JSON ya existe en el disco
    if RUTA_ARCHIVO_JSON.exists():
        with open(RUTA_ARCHIVO_JSON, mode="r", encoding="utf-8") as archivo:
            return json.load(archivo)
    # Si es la primera vez que se ejecuta el programa, devolvemos una lista vacía
    return []




# 3. Función para guardar un nuevo Pokémon en el archivo JSON evitando duplicados
def guardar_pokemon_en_json(pokemon_nuevo):
    """Agrega un nuevo Pokémon al historial JSON local si su ID no existe.


    Lee el historial actual, extrae los identificadores existentes y, en caso
    de no encontrar coincidencia, añade el nuevo registro y sobrescribe el
    archivo con formato legible (indentado a 4 espacios y caracteres UTF-8).


    Args:
        pokemon_nuevo (dict): Diccionario con los datos del Pokémon a guardar.
            Debe incluir obligatoriamente la clave "id".


    Returns:
        bool: True si el Pokémon era nuevo y se guardó correctamente en el
            archivo; False si su "id" ya estaba registrado y no se realizaron
            cambios en el disco.


    Raises:
        KeyError: Si pokemon_nuevo o algún elemento del historial carece de
            la clave "id".
        PermissionError: Si no se tienen permisos de escritura sobre el archivo.
    """
    historial = cargar_pokedex_local()
    
    # Creamos una lista rápida (list comprehension) con los IDs que ya están guardados
    ids_guardados = [item["id"] for item in historial]
    
    if pokemon_nuevo["id"] not in ids_guardados:
        historial.append(pokemon_nuevo)
        # Escribimos la lista actualizada en el archivo JSON con indentación de 4 espacios
        with open(RUTA_ARCHIVO_JSON, mode="w", encoding="utf-8") as archivo:
            json.dump(historial, archivo, indent=4, ensure_ascii=False)
        return True   # Indicamos que se guardó un nuevo registro
    
    return False      # Indicamos que el Pokémon ya existía en el archivo