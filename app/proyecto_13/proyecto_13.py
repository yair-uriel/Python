# ==============================================================================
# COMANDOS DE INSTALACIÓN Y EJECUCIÓN POR TERMINAL (Referencia rápida)
# ==============================================================================
# 'requests' y 'beautifulsoup4' son útiles para scraping sencillo/síncrono, pero este
# script utiliza exclusivamente 'scrapy' (un framework completo y asíncrono).
#
# DUDA COMÚN: "¿Tengo que ejecutar 'python -m scrapy runspider ...' para usar este archivo?"
# RESPUESTA: No. Ese comando se usa cuando creas Spiders sin menú interactivo.
# Como aquí importamos 'CrawlerProcess' en el Bloque 8, puedes ejecutar este archivo
# como un script normal de Python: 'python mi_spider.py'.
#
# pip install requests beautifulsoup4
# pip install scrapy
# python -m pip install scrapy
# python -m scrapy runspider mi_spider.py -o resultados.json




# ==============================================================================
# BLOQUE 1: IMPORTACIONES DEL FRAMEWORK Y PARSEO DE URLs
# ==============================================================================


# Importamos el framework principal 'scrapy' para acceder a su clase base 'Spider'.
import scrapy


# 'urlparse' (de la biblioteca estándar 'urllib.parse') descompone una URL completa
# (ej. "https://www.areandina.edu.co/noticias") en sus partes estructurales:
# scheme ('https'), netloc ('www.areandina.edu.co'), path ('/noticias'), etc.
from urllib.parse import urlparse


# 'CrawlerProcess' permite arrancar y controlar el motor interno de Scrapy (Twisted)
# directamente desde un script Python convencional, sin usar la CLI de Scrapy.
from scrapy.crawler import CrawlerProcess




# ==============================================================================
# BLOQUE 2: DEFINICIÓN DE LA ARAÑA (Programación Orientada a Objetos - Herencia)
# ==============================================================================


# Creamos nuestra propia clase 'MiSpider' heredando de 'scrapy.Spider'.
# Al heredar, nuestra clase adquiere automáticamente toda la maquinaria de red,
# cola de peticiones, manejo de cookies y exportación de datos de Scrapy.
class MiSpider(scrapy.Spider):
    # Atributo de clase obligatorio en Scrapy: identifica de forma única a esta araña
    # dentro de proyectos con múltiples spiders.
    name = "rastreador_dinamico"


    # 'custom_settings' sobrescribe la configuración global de Scrapy solo para esta araña:
    custom_settings = {
        # 1. USER_AGENT: Por defecto Scrapy se identifica como "Scrapy/2.x (+https://scrapy.org)",
        #    lo que hace que muchos servidores web lo bloqueen al instante (403 Forbidden).
        #    Aquí lo disfrazamos como un navegador Google Chrome en Windows 10.
        "USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",


        # 2. ROBOTSTXT_OBEY: Si es True, Scrapy lee primero '/robots.txt' y se niega a
        #    rastrear rutas prohibidas para bots. En False, ignora esas restricciones
        #    (usar siempre con responsabilidad ética y legal).
        "ROBOTSTXT_OBEY": False,


        # 3. LOG_LEVEL: Scrapy imprime decenas de líneas técnicas de depuración por segundo.
        #    Al ponerlo en "ERROR", silenciamos el ruido en consola y solo dejamos visibles
        #    nuestros propios 'print()' y los errores críticos.
        "LOG_LEVEL": "ERROR",
    }




    # ==========================================================================
    # BLOQUE 3: CONSTRUCTOR DINÁMICO (__init__)
    # ==========================================================================


    # Sobrescribimos el método constructor '__init__' para poder inyectar parámetros
    # personalizados desde el menú del usuario (url, modo, palabra).
    # '*args' y '**kwargs' recogen cualquier argumento interno adicional que Scrapy necesite.
    def __init__(self, url="", modo="todo", palabra="", *args, **kwargs):
        # 'super().__init__(...)' llama obligatoriamente al constructor de la clase padre
        # ('scrapy.Spider'). Si olvidas esta línea, Scrapy fallará al inicializar su logger
        # y sus atributos internos.
        super().__init__(*args, **kwargs)


        # 'self.start_urls' es una lista reservada de Scrapy. Contiene las direcciones
        # iniciales a las que Scrapy enviará peticiones HTTP GET automáticamente al arrancar.
        self.start_urls = [url]


        # Normalizamos el modo y la palabra clave a minúsculas para que las búsquedas
        # sean insensibles a mayúsculas/minúsculas (case-insensitive).
        self.modo = modo.lower()
        self.palabra = palabra.strip().lower()


        # Atributo de instancia para llevar la cuenta de cuántos elementos cumplen el filtro.
        self.contador_hallazgos = 0




    # ==========================================================================
    # BLOQUE 4: MOTOR DE FILTRADO
    # ==========================================================================


    def cumple_filtro(self, texto):
        # Si el usuario eligió extraer todo, cualquier texto aprueba inmediatamente.
        if self.modo == "todo":
            return True
        # Operador 'in' sobre strings: devuelve True si 'self.palabra' aparece como
        # subcadena en cualquier parte de 'texto.lower()', o False en caso contrario.
        return self.palabra in texto.lower()




    # ==========================================================================
    # BLOQUE 5: CALLBACK PRINCIPAL DE EXTRACCIÓN (Parsing HTML)
    # ==========================================================================


    # 'parse(self, response)' es el método callback por defecto de Scrapy.
    # Cuando Scrapy termina de descargar una URL de 'start_urls', empaqueta toda la
    # respuesta HTTP (código de estado, cabeceras y código fuente HTML) dentro del
    # objeto 'response' y llama automáticamente a este método.
    def parse(self, response):
        print(f"\n🌐 Conectado exitosamente a: {response.url} (Estado HTTP: {response.status})")
        print("🔍 Analizando estructura HTML...\n")


        # ----------------------------------------------------------------------
        # EXTRACCIÓN 1: Títulos principales (h1, h2, h3) mediante Selectores CSS
        # ----------------------------------------------------------------------
        # - response.css("h1::text, h2::text, h3::text"): Selecciona todas las etiquetas
        #   de encabezado h1, h2 y h3, y el pseudo-elemento '::text' extrae únicamente
        #   el texto interior descartando las etiquetas HTML (ej. <h1>Hola</h1> -> "Hola").
        # - .getall(): Devuelve una lista de Python con todos los textos encontrados.
        for titulo in response.css("h1::text, h2::text, h3::text").getall():
            # Eliminamos saltos de línea y tabulaciones típicos del código HTML crudo
            texto_limpio = titulo.strip()


            # Verificamos que no sea un string vacío y que pase el filtro de palabra clave
            if texto_limpio and self.cumple_filtro(texto_limpio):
                self.contador_hallazgos += 1
                print(f"📌 [TÍTULO] {texto_limpio}")


                # DUDA COMÚN: "¿Por qué usamos 'yield' aquí en vez de 'return' o 'append()'?"
                # RESPUESTA: En Scrapy, 'parse()' funciona como un generador. Cada vez que
                # haces 'yield' de un diccionario, se lo entregas al pipeline de exportación
                # (FEEDS) para que lo vaya escribiendo en el archivo JSON sin detener la araña
                # y sin saturar la memoria RAM aunque extraigas 100.000 registros.
                yield {
                    "tipo": "titulo",
                    "contenido": texto_limpio,
                    "url": response.url,
                }


        # ----------------------------------------------------------------------
        # EXTRACCIÓN 2: Enlaces (<a href="...">) y resolución de rutas relativas
        # ----------------------------------------------------------------------
        # Aquí iteramos sobre los objetos 'Selector' de cada etiqueta <a> completa
        # (no solo su texto) porque necesitamos extraer DOS datos de cada una: su texto y su href.
        for enlace in response.css("a"):
            # '.get()' (a diferencia de '.getall()') extrae solo el primer nodo de texto directo.
            texto = enlace.css("::text").get()


            # '.attrib.get("href")' accede de forma segura al atributo HTML 'href'.
            # Si una etiqueta <a> no tiene 'href', devuelve None en lugar de lanzar KeyError.
            href = enlace.attrib.get("href")


            if texto and texto.strip() and href:
                texto_limpio = texto.strip()


                # RESOLUCIÓN DE URLs RELATIVAS CON response.urljoin():
                # En HTML, muchos enlaces son relativos (ej. href="/contacto" o href="noticias.html").
                # 'response.urljoin(href)' los combina con 'response.url' para construir la
                # dirección web completa y navegable: "https://www.sitio.com/contacto".
                url_completa = response.urljoin(href)


                # Aplicamos el filtro tanto al texto visible del enlace como a su URL de destino
                if self.cumple_filtro(texto_limpio) or self.cumple_filtro(url_completa):
                    self.contador_hallazgos += 1
                    print(f"🔗 [ENLACE] {texto_limpio} -> {url_completa}")
                    yield {
                        "tipo": "enlace",
                        "texto": texto_limpio,
                        "destino": url_completa,
                    }


        print(f"\n✅ Rastreo finalizado. Total de elementos extraídos: {self.contador_hallazgos}")




# ==============================================================================
# BLOQUE 6: NORMALIZACIÓN DE ENTRADA DE URL
# ==============================================================================


def solicitar_url():
    url_por_defecto = "https://www.aws.com/"
    entrada = input(f"\nIngresa la URL a rastrear [Enter para '{url_por_defecto}']: ").strip()


    # Valor por defecto si el usuario presiona Enter vacío
    if not entrada:
        return url_por_defecto


    # '.startswith()' acepta una TUPLA de prefijos para verificar múltiples opciones a la vez.
    # Scrapy exige el esquema ('http://' o 'https://'); sin él lanzará ValueError: Missing scheme.
    if not entrada.startswith(("http://", "https://")):
        entrada = "https://" + entrada


    return entrada




# ==============================================================================
# BLOQUE 7: INTERFAZ DE CONSOLA Y CONFIGURACIÓN DE EXPORTACIÓN (FEEDS)
# ==============================================================================


def ejecutar_scraper():
    print("=========================================================")
    print("         SCRAPER WEB DINÁMICO - MOTOR SCRAPY 1.0")
    print("=========================================================")
    print("[1] Extraer TODO el contenido (títulos y enlaces)")
    print("[2] Buscar por PALABRA CLAVE específica")
    print("[3] Salir")


    opcion = input("\nElige una opción (1-3): ").strip()


    if opcion == "3":
        print("👋 Saliendo del scraper.")
        return
    elif opcion not in ("1", "2"):
        print("⚠️ Opción inválida.")
        return


    url_objetivo = solicitar_url()


    # CONSTRUCCIÓN SEGURA DE NOMBRE DE ARCHIVO:
    # 1. urlparse(url_objetivo).netloc -> extrae solo el dominio (ej. "www.aws.com").
    # 2. .replace("www.", "")         -> quita el prefijo "www." -> "aws.com".
    # 3. .replace(".", "_")           -> reemplaza puntos por guiones bajos -> "aws_com".
    # 4. or "sitio_web"               -> respaldo por si la URL ingresada no tenía dominio válido.
    dominio = urlparse(url_objetivo).netloc.replace("www.", "").replace(".", "_") or "sitio_web"


    match opcion:
        case "1":
            modo_elegido = "todo"
            palabra_clave = ""
            archivo_salida = f"{dominio}_completo.json"
        case "2":
            modo_elegido = "palabra"
            palabra_clave = input("Escribe la palabra clave a buscar (ej. psicología, noticias, contacto): ").strip()
            if not palabra_clave:
                print("⚠️ Debes ingresar una palabra clave válida.")
                return
            # Reemplazamos espacios por guiones bajos para evitar nombres de archivo con espacios
            archivo_salida = f"{dominio}{palabra_clave.lower().replace(' ', '')}.json"




    # ==========================================================================
    # BLOQUE 8: CONFIGURACIÓN DEL MOTOR Y EXPORTACIÓN AUTOMÁTICA (FEEDS)
    # ==========================================================================


    # 'FEEDS' es el sistema nativo de exportación de Scrapy. Todo diccionario emitido
    # con 'yield' dentro de 'parse()' será capturado y guardado automáticamente en
    # 'archivo_salida' siguiendo estas reglas:
    # - format: "json"   -> Genera una lista JSON válida [...]
    # - encoding: "utf8" -> Conserva tildes y eñes legibles
    # - indent: 4        -> Formatea el JSON con sangría legible
    # - overwrite: True  -> Sobrescribe el archivo si ya existía de una ejecución previa
    #                       (por defecto Scrapy añade al final y corrompe el JSON).
    proceso = CrawlerProcess(settings={
        "FEEDS": {
            archivo_salida: {
                "format": "json",
                "encoding": "utf8",
                "indent": 4,
                "overwrite": True,
            }
        }
    })




    # ==========================================================================
    # BLOQUE 9: INYECCIÓN DE ARGUMENTOS Y ARRANQUE DEL REACTOR TWISTED
    # ==========================================================================


    # 'proceso.crawl()' instancia la clase 'MiSpider' y le pasa los argumentos nombrados
    # ('url', 'modo', 'palabra') directamente a su método '__init__'.
    proceso.crawl(MiSpider, url=url_objetivo, modo=modo_elegido, palabra=palabra_clave)


    # 'proceso.start()' enciende el bucle de eventos asíncronos (Twisted Reactor) y bloquea
    # el script en esta línea hasta que la araña termine de descargar y procesar todas las URLs.
    #
    # ADVERTENCIA TÉCNICA IMPORTANTE: En Scrapy, el reactor de Twisted NO puede reiniciarse
    # dos veces dentro de la misma ejecución de Python. Por eso este menú ejecuta un rastreo
    # y finaliza, en lugar de estar envuelto en un 'while True'.
    proceso.start()
    print(f"💾 Resultados almacenados exitosamente en: '{archivo_salida}'\n")




# ==============================================================================
# BLOQUE 10: PUNTO DE ENTRADA
# ==============================================================================


if __name__ == "__main__":
    ejecutar_scraper()