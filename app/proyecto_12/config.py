# ==============================================================================
# BLOQUE 1: IMPORTACIÓN DE MANEJO DE RUTAS MULTIPLATAFORMA
# ==============================================================================


# Importamos exclusivamente la clase 'Path' desde el módulo nativo 'pathlib'.
#
# DUDA COMÚN: "¿Por qué no simplemente escribir el nombre del archivo como un string
# normal: RUTA_ARCHIVO_JSON = 'pokedex_guardada.json'?"
# RESPUESTA: Un string común ('str') es solo texto plano; no sabe si un archivo existe,
# ni puede leerlo, escribirlo o unir carpetas por sí solo. Al envolverlo en 'Path()',
# creamos un objeto inteligente multiplataforma (funciona idéntico en Windows, macOS
# y Linux) que luego nos permitirá hacer operaciones directas como:
#   - RUTA_ARCHIVO_JSON.exists()     -> Verificar si el historial ya fue creado.
#   - RUTA_ARCHIVO_JSON.read_text()  -> Leer el JSON en una sola línea.
#   - RUTA_ARCHIVO_JSON.write_text() -> Guardar datos sin usar 'with open(...)'.
from pathlib import Path




# ==============================================================================
# BLOQUE 2: DEFINICIÓN DE CONSTANTES DE CONFIGURACIÓN (Convención PEP 8)
# ==============================================================================


# NOTA DE ESTILO (PEP 8 - Guía oficial de estilo de Python):
# En Python no existen las constantes estrictas a nivel de lenguaje (como 'const' en
# JavaScript o 'final' en Java). Por convención universal entre desarrolladores,
# cualquier variable escrita completamente en MAYÚSCULAS_CON_GUIONES_BAJOS (SCREAMING_SNAKE_CASE)
# le indica al equipo: "Este valor es una configuración fija; léelo, pero NO lo modifiques
# durante la ejecución del programa".


# ------------------------------------------------------------------------------
# CONSTANTE 1: Endpoint Base de la API
# ------------------------------------------------------------------------------
# Guardamos la raíz de la dirección web (URL) del recurso 'pokemon' en la versión 2 de PokéAPI.
#
# DETALLE TÉCNICO CRUCIAL: Observa que la URL NO termina en barra inclinada ('/').
# ¿Por qué? Porque cuando el código principal construya la petición específica usando
# f-strings, lo hará de forma limpia y predecible así:
#   f"{URL_BASE_POKEAPI}/{nombre_pokemon}" -> "https://pokeapi.co/api/v2/pokemon/pikachu"
# Si terminara en '/', correríamos el riesgo de generar una doble barra ('//pokemon')
# que algunas APIs rechazan con error 404.
URL_BASE_POKEAPI = "https://pokeapi.co/api/v2/pokemon"




# ------------------------------------------------------------------------------
# CONSTANTE 2: Persistencia Local (Almacenamiento en disco)
# ------------------------------------------------------------------------------
# Define la ubicación donde nuestro programa guardará la caché o historial de Pokémon
# consultados para no tener que descargarlos de internet repetidamente.
#
# Al ser una ruta relativa (sin empezar por 'C:\' o '/'), Python buscará o creará
# este archivo en el directorio actual de trabajo (Current Working Directory) desde
# donde se ejecute el programa.
RUTA_ARCHIVO_JSON = Path("pokedex_guardada.json")




# ------------------------------------------------------------------------------
# CONSTANTE 3: Tolerancia a Fallos de Red (Resiliencia)
# ------------------------------------------------------------------------------
# Define el límite máximo de 10 segundos que nuestra aplicación esperará respuesta
# del servidor remoto (por ejemplo, al usar 'requests.get(..., timeout=TIMEOUT_SEGUNDOS)').
#
# DUDA COMÚN: "¿Qué pasa si NO defino un 'timeout' en una petición HTTP?"
# RESPUESTA (Error crítico de producción): En librerías como 'requests', el timeout por
# defecto es 'None' (espera infinita). Si el servidor de PokéAPI se cae o tu conexión
# Wi-Fi se congela a mitad de la descarga, tu programa se quedará bloqueado para siempre
# sin lanzar error ni devolver el control al usuario. Con 'TIMEOUT_SEGUNDOS = 10', si el
# servidor tarda más de 10 segundos en responder, Python corta la conexión y lanza una
# excepción controlada (Timeout / ReadTimeout) que podemos atrapar con 'try-except'.
TIMEOUT_SEGUNDOS = 10